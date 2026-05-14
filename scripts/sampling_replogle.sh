#!/bin/bash

ROOT_PATH="/projects/kiristern/PerturbDiff/"
PRETRAIN_CKPT_PATH="${ROOT_PATH}PerturbDiff_ckpt/finetuned_replogle.ckpt"

./scripts/run1.sh

REPLOGLE_SAMPLING_EXTRA="
model_checkpoint_path='$PRETRAIN_CKPT_PATH'
data=replogle_finetune
data.sample_replogle_only=true
data.selected_gene_file='${ROOT_PATH}PerturbDiff_data/perturb_data/selected_genes/replogle_real_selected_genes.pkl'
cov_encoding.celltype_encoding=llm
"

python ./src/apps/run/rawdata_diffusion_sampling.py \
$COMMON_SAMPLING \
$REPLOGLE_SAMPLING_EXTRA \
$COMMON_MODEL_12626 \
$COMMON_REPLOGLE_TRAIN \
$NO_WANDB