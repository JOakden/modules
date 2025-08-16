#!/bin/bash
#SBATCH --job-name=hbond_bd_analysis
#SBATCH --partition=medium 
#SBATCH --time=12:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=32G

python bdhbond.py
