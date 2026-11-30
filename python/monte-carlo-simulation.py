#!/usr/bin/env python3
# Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.

"""
Evaluate pathogenic variant ranking through repeated random sampling and plot
the convergence of the simulation.

Prerequisites:
- Python with Matplotlib, NumPy and pandas.
"""

# Imports
import argparse
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


class MonteCarlo:
    """
    Evaluate how often a pathogenic variant appears near the top of a ranking
    when sampled alongside benign variants.
    """

    def __init__(self, tsv_file):
        """
        This function creates an instance attribute:
            tsv = the input TSV file with ranking information of the
                  final set of variants.
        """
        self.tsv = tsv_file

    @property
    def tsv(self):
        """
        Return the dataframe containing the ranked variants.
        """
        return self._tsv

    @tsv.setter
    def tsv(self, value):
        """
        This function reads in a TSV file using the pandas module.
        """
        self._tsv = pd.read_csv(value, sep="\t")

    def run_simulation(self, initial_iterations=1000, target_precision=0.01):
        """
        Sample 99 benign variants and one pathogenic variant per iteration.
        Track whether the pathogenic variant appears in the top 15, top 10
        or first position. Repeat batches until the target precision is
        reached and plot convergence of the top-10 percentage.
        """
        benign_rows = self.tsv[self.tsv["CLASS"] == "Benign"]
        pathogenic_rows = self.tsv[self.tsv["CLASS"] == "Pathogenic"]
        top_15_count = 0
        top_10_count = 0
        number_1_count = 0
        top_15_percentages = []
        top_10_percentages = []
        current_precision = float("inf")
        total_iterations = 0
        while current_precision > target_precision:
            for _ in range(initial_iterations):
                sampled_benign = benign_rows.sample(n=99, replace=False)
                sampled_pathogenic = pathogenic_rows.sample(n=1, replace=False)
                combined_sample = pd.concat(
                    [sampled_benign, sampled_pathogenic]
                )
                combined_sample = combined_sample.sort_values(
                    by="VARIANT_RANK", ascending=False
                )
                top_15 = combined_sample.head(15)
                top_10 = combined_sample.head(10)
                top_1 = combined_sample.head(1)
                if sampled_pathogenic.index[0] in top_15.index:
                    top_15_count += 1
                if sampled_pathogenic.index[0] in top_10.index:
                    top_10_count += 1
                if sampled_pathogenic.index[0] == top_1.index[0]:
                    number_1_count += 1

            total_iterations += initial_iterations
            top_15_percentage = (top_15_count / total_iterations) * 100
            top_10_percentage = (top_10_count / total_iterations) * 100
            number_1_percentage = (number_1_count / total_iterations) * 100
            top_15_percentages.append(top_15_percentage)
            top_10_percentages.append(top_10_percentage)

            if len(top_10_percentages) > 1:
                current_precision = np.std(top_10_percentages) / np.sqrt(
                    len(top_10_percentages)
                )
                print(
                    f"Iteration {total_iterations}: "
                    f"Top 15% = {top_15_percentage:.2f}%, "
                    f"Top 10% = {top_10_percentage:.2f}%, "
                    f"Top 1% = {number_1_percentage:.2f}%, "
                    f"Precision = {current_precision:.6f}"
                )

        print(f"Converged with {total_iterations} iterations.")
        print(f"Pathogenic row in top 15: {top_15_percentage:.2f}%")
        print(f"Pathogenic row in top 10: {top_10_percentage:.2f}%")
        print(f"Pathogenic row is number 1: {number_1_percentage:.2f}%")

        plt.figure(figsize=(10, 6))
        plt.plot(
            range(len(top_10_percentages)),
            top_10_percentages,
            marker="o",
            linestyle="-",
            color="#EC9E62",
            label="Top 10",
        )
        plt.xlabel("Number of iterations (in thousands)")
        plt.ylabel(
            "Percentage of simulations with pathogenic variant in top ranks"
        )
        plt.legend()
        plt.grid(True)
        plt.savefig(
            "/mnt/flashblade01/scratch/j.boom/data/FR07961006.ranking.monte.carlo.simulation.convergence.png",
            dpi=600,
        )


def parse_argvs():
    """
    This function handles all positional arguments that the script accepts,
    including version and help pages.
    """
    description = "This script runs a Monte-Carlo simulation on the\
                   meningioma test dataset in order to calculate the\
                   performance of the ranking."
    epilog = "This python script has one dependency: pandas."
    parser = argparse.ArgumentParser(
        description=description,
        epilog=epilog,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "-t",
        "--tsv",
        action="store",
        dest="tsv_file",
        type=str,
        default=argparse.SUPPRESS,
        help="the full path to the tsv file with ranked variants.",
    )
    parser.add_argument(
        "-v", "--version", action="version", version="%(prog)s [1.0]]"
    )
    argvs = parser.parse_args()
    return argvs


def main():
    """
    This function calls all processing functions in correct order.
    """
    user_arguments = parse_argvs()
    monte_carlo = MonteCarlo(user_arguments.tsv_file)
    simulation = monte_carlo.run_simulation()


if __name__ == "__main__":
    main()
