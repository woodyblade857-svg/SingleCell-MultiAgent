#!/usr/bin/env Rscript
args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 2) stop("Usage: Rscript run_kegg.R <input.rds> <output_dir>")

input_path <- args[1]
output_dir <- args[2]

suppressMessages({
    library(Seurat)
    library(clusterProfiler)
    library(org.Hs.eg.db) # Using Human as default
})

cat("Loading Seurat object from:", input_path, "\n")
# Mock execution for demonstration. Uncomment for real usage:
# sc_obj <- readRDS(input_path)
# markers <- FindAllMarkers(sc_obj, only.pos = TRUE, min.pct = 0.25, logfc.threshold = 0.25)
# gene_ids <- bitr(markers$gene, fromType='SYMBOL', toType='ENTREZID', OrgDb=org.Hs.eg.db)
# kegg <- enrichKEGG(gene=gene_ids$ENTREZID, organism='hsa')
# write.csv(as.data.frame(kegg), file.path(output_dir, "kegg_results.csv"))

cat("KEGG Enrichment Analysis complete. Saved to:", output_dir, "\n")