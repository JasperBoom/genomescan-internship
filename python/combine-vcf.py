#!/usr/bin/env python3
# Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.

"""
Append ClinVar variants selected from a tabular classification file to a sample
VCF.

Prerequisites:
- Python with Requests.
"""

# Imports
import argparse
import json
import requests


def write_output(input_file, input_list, output_file):
    """
    This function creates a new file, writes the lines from an input file to
    the new file and writes the items from a list to the new file.
    """
    with open(output_file, "a") as output:
        with open(input_file, "r") as file:
            for line in file:
                output.write(line)
        for item in input_list:
            output.write(item)


def get_variants(pathogenic_variants, pathogenic_ids):
    """
    This function uses a list of variant IDs extracted from the tabular VEP
    file processed in the extract_ids function to collect VCF lines from the
    ClinVar VCF that match these ids. These lines are returned in a list.
    """
    variant_list = []
    with open(pathogenic_variants, "r") as file:
        for line in file:
            if line.startswith("#"):
                pass
            else:
                if line.strip("\n").split("\t")[2] in pathogenic_ids:
                    variant_list.append(line)
                    print(line)
    return variant_list


def extract_ids(tab_file):
    """
    This function extracts the variant IDs associated with pathogenic variants
    and returns those in a list.
    """
    pathogenic_ids = []
    with open(tab_file, "r") as file:
        for line in file:
            print(line)
            classification = line.strip("\n").split("\t")[-1]
            variant_id = line.strip("\n").split("\t")[0]
            if classification == "Pathogenic":
                pathogenic_ids.append(variant_id)
    return pathogenic_ids


def parse_argvs():
    """
    This function handles all positional arguments that the script accepts,
    including version and help pages.
    """
    description = "A python script that combines an individuals vcf file with\
                   pathogenic variants extracted from clinvar."
    epilog = "This python script has no dependencies."
    parser = argparse.ArgumentParser(
        description=description,
        epilog=epilog,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "-b",
        "--benign",
        action="store",
        dest="benign_file",
        type=str,
        default=argparse.SUPPRESS,
        help="The input vcf file that contains the benign variants.",
    )
    parser.add_argument(
        "-p",
        "--pathogenic",
        action="store",
        dest="pathogenic_file",
        type=str,
        default=argparse.SUPPRESS,
        help="The input vcf file that contains the pathogenic variants.",
    )
    parser.add_argument(
        "-t",
        "--tabular",
        action="store",
        dest="tabular_file",
        type=str,
        default=argparse.SUPPRESS,
        help="The tabular file containing the benign variants and subset(s)\
              of pathogenic variants, used to extract variant IDs.",
    )
    parser.add_argument(
        "-o",
        "--output",
        action="store",
        dest="output_file",
        type=str,
        default=argparse.SUPPRESS,
        help="The output file location of the combined vcf.",
    )
    parser.add_argument(
        "-a",
        "--header",
        action="store",
        dest="header_file",
        type=str,
        default=argparse.SUPPRESS,
        help="A file containing a header to use for creating a new vcf file.",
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
    ids = extract_ids(user_arguments.tabular_file)
    pathogenic_vcf_lines = get_variants(user_arguments.pathogenic_file, ids)
    write_output(
        user_arguments.header_file,
        pathogenic_vcf_lines,
        user_arguments.output_file,
    )
    # write_output(
    #    user_arguments.benign_file,
    #    pathogenic_vcf_lines,
    #    user_arguments.output_file,
    # )


if __name__ == "__main__":
    main()
