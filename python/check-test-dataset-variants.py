#!/usr/bin/env python3
# Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.

"""
Compare retained variants with known test-set classes and print classification
counts.

Prerequisites:
- Python with cyvcf2 and pandas.
"""

# Imports
import argparse
import ast
import pandas as pd
from cyvcf2 import VCF


def process_vcf(all_variants, final_variant_dict):
    """
    Print classification counts by comparing known VCF classes with retained
    variants. Variants absent from the final set are treated as benign.
    """
    AB = AP = 0
    TP = TN = FP = FN = 0
    for variant in all_variants:
        key = (variant.CHROM, variant.POS, variant.REF, tuple(variant.ALT))
        actual_class = variant.INFO.get("Class", "")
        if actual_class == "Benign":
            AB += 1
        elif actual_class == "Pathogenic":
            AP += 1
        if key in final_variant_dict:
            predicted_class = final_variant_dict[key]
        else:
            predicted_class = "Benign"
        if actual_class == "Pathogenic" and predicted_class == "Pathogenic":
            TP += 1
        elif actual_class == "Benign" and predicted_class == "Benign":
            TN += 1
        elif actual_class == "Benign" and predicted_class == "Pathogenic":
            FP += 1
        elif actual_class == "Pathogenic" and predicted_class == "Benign":
            FN += 1
    print(f"True Positives (TP): {TP}")
    print(f"True Negatives (TN): {TN}")
    print(f"False Positives (FP): {FP}")
    print(f"False Negatives (FN): {FN}")
    print(f"Actual Benign (AB): {AB}")
    print(f"Actual Pathogenic (AP): {AP}")


def process_tsv(final_variants):
    """
    Map chromosome, position and allele tuples from the final TSV to the
    predicted pathogenic class.
    """
    variant_dict = {}
    for index, row in final_variants.iterrows():
        key = (
            row["CHROM"],
            row["POS"],
            row["REF"],
            tuple(ast.literal_eval(row["ALT"])),
        )
        variant_dict[key] = "Pathogenic"
    return variant_dict


def load_files(all_variants, final_Variants):
    """
    Return a cyvcf2 reader for the test VCF and a dataframe for the final TSV.
    """
    all_object = VCF(all_variants)
    final_object = pd.read_csv(final_Variants, delimiter="\t")
    return all_object, final_object


def parse_argvs():
    """
    This function handles all positional arguments that the script accepts,
    including version and help pages.
    """
    description = ""
    epilog = "This python script has no dependencies"
    parser = argparse.ArgumentParser(
        description=description,
        epilog=epilog,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "-a",
        "--all",
        action="store",
        dest="all_variants",
        type=str,
        default=argparse.SUPPRESS,
        help="the full path to the vcf file with all variants from the test\
              dataset.",
    )
    parser.add_argument(
        "-f",
        "--final",
        action="store",
        dest="final_variant_set",
        type=str,
        default=argparse.SUPPRESS,
        help="the full path to the tsv file with ranked variants from the test\
              dataset.",
    )
    parser.add_argument(
        "-o",
        "--output",
        action="store",
        dest="output_folder",
        type=str,
        default=argparse.SUPPRESS,
        help="the full path to the output folder.",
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
    objects = load_files(
        user_arguments.all_variants, user_arguments.final_variant_set
    )
    final_variant_dict = process_tsv(objects[1])
    process_vcf(objects[0], final_variant_dict)


if __name__ == "__main__":
    main()
