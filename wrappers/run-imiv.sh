#!/usr/bin/env bash
# Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.

#SBATCH --job-name="imiv"
#SBATCH --mem=10G
#SBATCH --cpus-per-task=1
#SBATCH --export=ALL
#SBATCH --output="/mnt/titan/users/j.boom/logs/R-%x-%j.log"
#SBATCH --error="/mnt/titan/users/j.boom/errors/R-%x-%j.error"
#SBATCH --partition=all

run_script() {
    # This function runs the imiv script on all VCF files in the specified
    # folder. This inserts a meningioma pathogenic variant, sorts the VCF
    # file, compresses it and creates an index. The additional parts like
    # compression and indexing do not yet work.
    # This script is aimed at using patient data from GenomeScan, which
    # includes a stats file part of the DRAGEN pipeline.
    source /home/j.boom/miniconda3/bin/activate base
    for file in /mnt/titan/users/j.boom/data/vcf/*.vcf;
    do
        python3 /home/j.boom/develop/genomescan/src/python/imiv.py \
            --input "${file}" \
            --stats "/mnt/titan/users/j.boom/data/vcf/stats.tsv" \
            --meningioma "/mnt/titan/users/j.boom/test-data/clinvar-giab-test-data/meningioma/pathogenic.vcf" \
            --output "/mnt/titan/users/j.boom/data/vcf/adjusted/";
    done
}

main() {
    # This function calls all processing functions in correct order.
    run_script
}

# Arguments
# https://kodekloud.com/blog/bash-getopts/
OPT_STRING="i:vh"
while getopts ${OPT_STRING} option; do
    case ${option} in
        i)
            python_file=${OPTARG}
            ;;
        v)
            echo ""
            echo "run-imiv.sh [1.0]"
            echo ""

            exit
            ;;
        h)
            echo ""
            echo "Usage: run-imiv.sh [-v] [-h]"
            echo ""
            echo "Optional arguments:"
            echo " -v          Show the software's version number and exit."
            echo " -h          Show this help page and exit."
            echo ""
            echo "This script runs the imiv script that adjusts vcf files."
            echo ""

            exit
            ;;
        \?)
            echo ""
            echo "You've entered an invalid option: -${OPTARG}."
            echo "Please use the -h option for correct formatting information."
            echo ""

            exit
            ;;
        :)
            echo ""
            echo "You've entered an invalid option: -${OPTARG}."
            echo "Please use the -h option for correct formatting information."
            echo ""

            exit
            ;;
    esac
done

main