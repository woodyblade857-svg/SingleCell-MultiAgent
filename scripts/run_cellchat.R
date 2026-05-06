#!/usr/bin/env Rscript
args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 2) stop("Usage: Rscript run_cellchat.R <input.rds> <output_dir>")

input_path <- args[1]
output_dir <- args[2]

suppressMessages({
    library(Seurat)
    library(CellChat)
})

cat("Initializing CellChat for:", input_path, "\n")
# Mock execution for demonstration. Uncomment for real usage:
# data.input <- GetAssayData(readRDS(input_path), assay = "RNA", slot = "data")
# ... CellChat Workflow ...
# pdf(file.path(output_dir, "cell_communication_net.pdf"))
# ... plot ...
# dev.off()

cat("CellChat Communication Analysis complete. Results in:", output_dir, "\n")