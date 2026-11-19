
import os

os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

import random
import argparse
import numpy as np
import torch

from fld.metrics.FID import FID
from fld.metrics.KID import KID
from fld.metrics.FLD import FLD
from fld.features.InceptionFeatureExtractor import InceptionFeatureExtractor

def set_seed(seed=42):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)

    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--dataset_name',
        type=str,
        required=True
    )

    parser.add_argument(
        '--generate_name',
        type=str,
        required=True
    )

    parser.add_argument(
        '--seed',
        type=int,
        default=42
    )

    return parser.parse_args()


args = get_args()
set_seed(args.seed)

train_folder = (
    "/mnt/diskB/xie/A_DATASET/"
    + args.dataset_name + "_resize/imgs/train"
)

test_folder = (
    "/mnt/diskB/xie/A_DATASET/"
    + args.dataset_name + "_resize/imgs/test"
)

generate_folder = (
    "/mnt/diskB/xie/nnUNet/DATASET/nnUNet_raw/Dataset"
    + args.generate_name + "/imagesTr"
)

for folder in [train_folder, test_folder, generate_folder]:
    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Directory not found: {folder}")

feature_extractor = InceptionFeatureExtractor()

imgs_train_feat = feature_extractor.get_dir_features(
    train_folder,
    extension="png"
)

imgs_test_feat = feature_extractor.get_dir_features(
    test_folder,
    extension="png"
)

gen_feat = feature_extractor.get_dir_features(
    generate_folder,
    extension="png"
)

print(f"Train: {len(imgs_train_feat)}")
print(f"Test: {len(imgs_test_feat)}")
print(f"Generated: {len(gen_feat)}")
print(f"Seed: {args.seed}")


# =========================
# 5. FID
# =========================
set_seed(args.seed)

fid_val = FID().compute_metric(
    imgs_train_feat,
    None,
    gen_feat
)

print(f"FID: {fid_val:.6f}")

set_seed(args.seed)

kid_val = KID().compute_metric(
    imgs_train_feat,
    None,
    gen_feat
)

print(f"KID: {kid_val:.6f}")

set_seed(args.seed)

fld_val = FLD().compute_metric(
    imgs_train_feat,
    imgs_test_feat,
    gen_feat
)

print(f"FLD: {fld_val:.6f}")

with open("score.txt", "a") as f:
    result_str = (
        f"{args.generate_name}:\n"
        f"Seed: {args.seed}\n"
        f"FID: {fid_val:.6f}\n"
        f"KID: {kid_val:.6f}\n"
        f"FLD: {fld_val:.6f}\n\n"
    )

    f.write(result_str)

print("Evaluation completed!")
