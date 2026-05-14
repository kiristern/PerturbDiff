from huggingface_hub import hf_hub_download
import os

def download_data():
    # Create data directory structure
    os.makedirs("./PerturbDiff_data/perturb_data/gene_names", exist_ok=True)
    os.makedirs("./PerturbDiff_data/perturb_data/indices_cache", exist_ok=True)
    os.makedirs("./PerturbDiff_data/perturb_data/meta_data", exist_ok=True)
    os.makedirs("./PerturbDiff_data/perturb_data/selected_genes", exist_ok=True)
    # os.makedirs("./PerturbDiff_data/perturb_data/finetune_data/nadig_processed_data", exist_ok=True)

    files_to_download = [
        "perturb_data/gene_names/replogle_gene_emb_dict_perturbation_emb_dict.pkl",
        "perturb_data/meta_data/new_all_emb.pkl",
        "perturb_data/selected_genes/replogle_real_selected_genes.pkl",
        "perturb_data/selected_genes/merged_pbmc_tahoe_rep_cellxgene_genes_mapped.pkl",
        "perturb_data/selected_genes/vocab_id2name.csv",
        "perturb_data/indices_cache/grouped_pert_data_indices_replogle_test.pkl",
        "perturb_data/indices_cache/grouped_pert_data_indices_replogle_train.pkl",
        "perturb_data/indices_cache/grouped_pert_data_indices_replogle_validation.pkl",
        "perturb_data/indices_cache/grouped_pert_num_cell_replogle_test.pkl",
        "perturb_data/indices_cache/grouped_pert_num_cell_replogle_train.pkl",
        "perturb_data/indices_cache/grouped_pert_num_cell_replogle_validation.pkl",
        "perturb_data/finetune_data/nadig_processed_data/replogle.h5ad.zst"
    ]

    print("Downloading from HuggingFace dataset...\n")
    for file_path in files_to_download:
        print(f"Downloading {file_path.split('/')[-1]}...", end=" ")
        hf_hub_download(
            repo_id="katarinayuan/PerturbDiff_data",
            repo_type="dataset",
            filename=file_path,
            local_dir="./PerturbDiff_data"
        )

def download_checkpoint():
    ckpt_to_download = [
        "finetuned_replogle.ckpt",
        "from_scratch_replogle.ckpt",
        "pretrained.ckpt",
    ]
    # Create checkpoint directory
    os.makedirs("./PerturbDiff_ckpt", exist_ok=True)

    print("Downloading from HuggingFace checkpoint...\n")
    for file_path in ckpt_to_download:
        print(f"Downloading {file_path.split('/')[-1]}...", end=" ")
        hf_hub_download(
            repo_id="katarinayuan/PerturbDiff_release_ckpt",
            repo_type="model",
            filename=file_path,
            local_dir="./PerturbDiff_ckpt"
        )

if __name__ == "__main__":
    # download_data()
    download_checkpoint()