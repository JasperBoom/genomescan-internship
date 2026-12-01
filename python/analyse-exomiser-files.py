#!/usr/bin/env python3
# Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.

"""
Plot ROC curves and select a priority-score threshold from Exomiser
classification results.

Prerequisites:
- Python with Matplotlib, NumPy and pandas.
"""

# Imports
import argparse
import glob
import multiprocessing
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class Data:
    """
    Read a TSV file with pandas and calculate true positive, true negative,
    false positive and false negative counts. Retrieve the minimal priority
    score used by Exomiser from the input filename.

    This function creates a number of class attributes:
        file_path = an empty string that is filled with the full path to
                    the input TSV file.
    """

    file_path = ""

    def __init__(self, tsv_file):
        """
        This function creates an instance attribute:
            tsv_file = a TSV file with Exomiser annotation and class info
                       originating from a VCF file.
        """
        self.tsv_file = tsv_file

    @property
    def tsv_file(self):
        """
        This function converts tsv_file to a property which results in a pd
        dataframe.
        """
        return self._tsv_file

    @tsv_file.setter
    def tsv_file(self, value):
        """
        This function reads in a TSV file and converts it into a pd dataframe.
        """
        self.file_path = value
        self._tsv_file = pd.read_csv(value, sep="\t")

    def calculate_metrics(self):
        """
        This function calculates the true positive, true negative, false
        positive and false negative metrics based on the predicted and known
        class information in the dataframe. This is returned in a list.
        """
        TP = (
            (self.tsv_file["PREDICTED_CLASS"] == "Pathogenic")
            & (self.tsv_file["KNOWN_CLASS"] == "Pathogenic")
        ).sum()
        TN = (
            (self.tsv_file["PREDICTED_CLASS"] == "Benign")
            & (self.tsv_file["KNOWN_CLASS"] == "Benign")
        ).sum()
        FP = (
            (self.tsv_file["PREDICTED_CLASS"] == "Pathogenic")
            & (self.tsv_file["KNOWN_CLASS"] == "Benign")
        ).sum()
        FN = (
            (self.tsv_file["PREDICTED_CLASS"] == "Benign")
            & (self.tsv_file["KNOWN_CLASS"] == "Pathogenic")
        ).sum()
        return [TN, FN, FP, TP]

    def get_minimal_priority_score(self):
        """
        This function used the file path of the input TSV file and isolates the
        minimal priority score in the file name. This is returned.
        """
        return self.file_path.split("/")[-1].strip(".tsv").split("_")[-1]


class ReceiverOperatorCurve:
    """
    This class creates an ROC plot including an AUC for the input dictionary of
    confusion matrices. The ROC plot is written to a png file.

    This function creates a number of class attributes:
        tpr_dict = an empty dictionary that will store the true positive
                   rates with the minimal priority score as key.
        fpr_dict = an empty dictionary that will store the false positive
                   rates with the minimal priority score as key.
        tpr_values = a flattened list version of tpr_dict.
        fpr_values = a flattened list version of fpr_dict.
        thresholds = a list of thresholds.
        optimal_threshold = the threshold with the optimal tpr and fpr.
    """

    tpr_dict = {}
    fpr_dict = {}
    tpr_values = []
    fpr_values = []
    thresholds = []
    optimal_threshold = 0
    optimal_threshold_index = 0

    def __init__(self, confusion_matrix_dictionary, results_folder):
        """
        This function creates an instance attribute:
            confusion_matrix_dictionary = a dictionary containing minimal
                                          priority scores as keys and
                                          confusion matrix metrics as
                                          values.
            results_folder = the folder with the Exomiser output files.
        """
        self.confusion_matrix_dictionary = confusion_matrix_dictionary
        self.results_folder = results_folder

    def calculate_tpr_fpr(self):
        """
        This function calculates the true positive rate and false positive rate
        for all thresholds in the input dictionary. These rates are stored in
        dictionaries.
        """
        for threshold, values in self.confusion_matrix_dictionary.items():
            tn, fn, fp, tp = values
            self.tpr_dict[threshold] = 0.0 if tp + fn == 0 else tp / (tp + fn)
            self.fpr_dict[threshold] = 0.0 if fp + tn == 0 else fp / (fp + tn)

    def calculate_optimal_threshold(self):
        """
        This function calculates the optimal threshold on which to do
        classification. This thresholds is retrieved from the set of minimal
        priority scores that were tested.
        """
        youden_j = np.array(self.tpr_values) - np.array(self.fpr_values)
        self.optimal_threshold = self.thresholds[np.argmax(youden_j)]
        self.optimal_threshold_index = self.thresholds.index(
            self.thresholds[np.argmax(youden_j)]
        )

    def plot_roc_curve(self):
        """
        This function creates a ROC plot with the TPR and FPR values for all
        tested minimal priority scores. Additionally, it adds a point with text
        for the minimal priority score that performs best.
        """
        self.thresholds = sorted(
            [
                str(f"{float(threshold):.2f}")
                for threshold in self.tpr_dict.keys()
            ]
        )
        for threshold in self.thresholds:
            self.tpr_values.append(self.tpr_dict[str(threshold)])
            self.fpr_values.append(self.fpr_dict[str(threshold)])
        self.tpr_values.insert(0, 1.0)
        self.fpr_values.insert(0, 1.0)
        self.calculate_optimal_threshold()
        auc = np.trapz(sorted(self.tpr_values), sorted(self.fpr_values))
        plt.plot(
            self.fpr_values,
            self.tpr_values,
            label="ROC Curve",
            color="#83b96d",
        )
        plt.xlabel("False Positive Rate")
        plt.ylabel("True Positive Rate")
        plt.scatter(
            self.fpr_values[self.optimal_threshold_index],
            self.tpr_values[self.optimal_threshold_index],
            color="#00a6cf",
            label="Optimal Threshold",
            zorder=5,
        )
        plt.text(
            self.fpr_values[self.optimal_threshold_index] + 0.1,
            self.tpr_values[self.optimal_threshold_index] - 0.05,
            f"{self.optimal_threshold}",
            fontsize=8,
            ha="right",
        )
        plt.text(
            0.6,
            0.3,
            f"AUC = {auc:.4f}",
            fontsize=12,
            ha="center",
            transform=plt.gca().transAxes,
        )
        plt.legend()
        plt.savefig(self.results_folder + "/roc-exomiser-thresholding.png")
        plt.clf()


def process_data(file):
    """
    This function creates a Data object using the input TSV file and returns
    the minimal priority score used to create the input TSV file and the tn,
    fn, fp and tp metrics.
    """
    dataframe = Data(file)
    return (
        dataframe.get_minimal_priority_score(),
        dataframe.calculate_metrics(),
    )


def parse_argvs():
    """
    This function handles all positional arguments that the script accepts,
    including version and help pages.
    """
    description = "This python script is used to create an ROC plot for the\
                   range of minimal priority score test runs with Exomiser. It\
                   also determines the optimal minimal priority score."
    epilog = "This python script has three dependencies: matplotlib,\
              numpy & pandas."
    parser = argparse.ArgumentParser(
        description=description,
        epilog=epilog,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "-r",
        "--results",
        action="store",
        dest="results_folder",
        type=str,
        default=argparse.SUPPRESS,
        help="the full path to the main folder with the exomiser tsv results.",
    )
    parser.add_argument(
        "-c",
        "--cores",
        action="store",
        dest="cores",
        type=int,
        default=1,
        help="the number of cpu cores to assign to multiprocessing",
    )
    parser.add_argument(
        "-v", "--version", action="version", version="%(prog)s [1.0]]"
    )
    argvs = parser.parse_args()
    return argvs


def main():
    """
    This function calls all processing functions in correct order. It also
    creates a multiprocessing pool to handle multiple cores.
    """
    user_arguments = parse_argvs()
    pool = multiprocessing.Pool(processes=user_arguments.cores)
    results = pool.starmap(
        process_data,
        [
            (filename,)
            for filename in glob.glob(
                os.path.join(user_arguments.results_folder, "*.tsv")
            )
        ],
    )
    pool.close()
    pool.join()
    confusion_matrix_dictionary = {}
    for matrix in results:
        key, value = matrix
        confusion_matrix_dictionary[key] = value
    roc_plot = ReceiverOperatorCurve(
        confusion_matrix_dictionary, user_arguments.results_folder
    )
    roc_plot.calculate_tpr_fpr()
    roc_plot.plot_roc_curve()


if __name__ == "__main__":
    main()
