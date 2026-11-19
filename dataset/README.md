# Dataset partition audit

The records describe the fixed train/test partitions in dataset.
For the three-dimensional MRI and CT datasets (FeTS, CHAOS, and Prostate),
patients were partitioned **before** two-dimensional slices were extracted.
All slices from the same patient were assigned exclusively to either
training or testing. The remaining datasets use fixed image-level
partitions. Every model in the benchmark uses the same partition for a
given dataset. Image counts below refer to processed images or slices.

## CSV files

- `Chaos.csv`, `FeTS.csv`, `Fundus.csv`, `ISIC.csv`, `Nuclei.csv`,
  `Polyp.csv`, and `Prostate.csv` list each processed image or slice,
  its train/test split, paired image and mask filenames, source group,
  case ID, and centre code.
- `source_allocations.csv` summarizes train/test image and case counts
  by source group and centre, including the number of case IDs shared
  across splits.
- `volume_allocations.csv` lists each MRI/CT case, its split, and
  its number of extracted slices.

## Overall allocation

| Dataset | Train images/slices | Test images/slices | Train cases | Test cases | Shared case IDs |
|---|---:|---:|---:|---:|---:|
| Chaos | 2,299 | 575 | 16 | 4 | 0 |
| Prostate | 3,005 | 882 | 89 | 27 | 0 |
| Polyp | 1,750 | 438 | — | — | — |
| Fundus | 2,377 | 594 | — | — | — |
| ISIC | 2,000 | 600 | — | — | — |
| FeTS | 24,256 | 6,104 | 767 | 195 | 0 |
| Nuclei | 713 | 174 | — | — | — |

## Source and centre allocation

`source_allocations.csv` is the machine-readable allocation table.

| Dataset | Source collection | Origin group | Centre code | Train images/slices | Test images/slices | Train cases | Test cases |
|---|---|---|---|---:|---:|---:|---:|
| Chaos | CHAOS CT | CHAOS | DEU Hospital | 2,299 | 575 | 16 | 4 |
| FeTS | FeTS-labeled MRI | FeTS2022 | — | 24,256 | 6,104 | 767 | 195 |
| Fundus | Drishti-GS | drishtiGS_ | — | 81 | 20 | — | — |
| Fundus | G1020 | image_ | — | 816 | 204 | — | — |
| Fundus | ORIGA | numeric | — | 520 | 130 | — | — |
| Fundus | REFUGE | T | — | 317 | 83 | — | — |
| Fundus | REFUGE | V | — | 323 | 77 | — | — |
| Fundus | REFUGE | g | — | 30 | 10 | — | — |
| Fundus | REFUGE | n | — | 290 | 70 | — | — |
| ISIC | ISIC2017 | ISIC2017 | — | 2,000 | 600 | — | — |
| Nuclei | MoNuSAC2018 | MoNuSAC2018 | — | 26 | 6 | — | — |
| Nuclei | MoNuSAC2020 | MoNuSAC2020 | — | 167 | 41 | — | — |
| Nuclei | PanNuke2Adrenal_gland | PanNuke2Adrenal_gland | — | 119 | 29 | — | — |
| Nuclei | PanNuke2Esophagus | PanNuke2Esophagus | — | 103 | 25 | — | — |
| Nuclei | PanNuke3Bile-duct | PanNuke3Bile-duct | — | 127 | 31 | — | — |
| Nuclei | PanNuke3Uterus | PanNuke3Uterus | — | 131 | 32 | — | — |
| Nuclei | TNBC | TNBC | — | 40 | 10 | — | — |
| Polyp | CVC-ClinicDB | CVC-ClinicDB | — | 479 | 133 | — | — |
| Polyp | CVC-ColonDB | CVC-ColonDB | — | 305 | 75 | — | — |
| Polyp | ETIS | ETIS | — | 160 | 36 | — | — |
| Polyp | Kvasir-SEG | Kvasir-SEG | — | 806 | 194 | — | — |
| Prostate | I2CVB | I2CVB | I2CVB | 960 | 256 | 15 | 4 |
| Prostate | NCI-ISBI13-associated | ISBI | ISBI | 450 | 128 | 23 | 7 |
| Prostate | NCI-ISBI13-associated | ISBI_1.5 | ISBI_1.5 | 740 | 226 | 23 | 7 |
| Prostate | PROMISE12-associated | BIDMC | BIDMC | 396 | 125 | 9 | 3 |
| Prostate | PROMISE12-associated | HK | HK | 216 | 72 | 9 | 3 |
| Prostate | PROMISE12-associated | UCL | UCL | 243 | 75 | 10 | 3 |

## Dataset composition

**Fundus.** Retinal fundus photographs with optic disc/cup masks are
drawn from ORIGA [1], REFUGE [2], G1020 [3], and Drishti-GS [4].
The four source collections contribute 2,377 training and 594 testing images.

**ISIC.** The ISIC 2017 dermoscopic lesion collection [5] contributes
2,000 training and 600 testing images with segmentation masks.

**Polyp.** The endoscopy collection combines CVC-ClinicDB, CVC-ColonDB,
Kvasir-SEG, and ETIS, as used in polyp-segmentation benchmarking [6].
It contains 1,750 training and 438 testing images.

**Nuclei.** The histopathology collection combines the locally named
`MoNuSAC2018` [7] and `MoNuSAC2020` [8] directories, four PanNuke
fold/tissue subsets (Adrenal gland, Esophagus, Bile duct, and Uterus) [9],
and TNBC [10]. It contains 713 training and 174 testing images.

**FeTS.** The brain-tumour MRI collection contains `FeTS2022_...`
cases derived from the FeTS challenge data [11]. It contributes 767
training patients (24,256 slices) and 195 testing patients (6,104 slices).

**CHAOS.** The abdominal CT collection comes from Dokuz Eylul University
Hospital [12]. It contributes 16 training patients (2,299 slices) and
four testing patients (575 slices) for liver segmentation.

**Prostate.** The T2-weighted prostate MRI collection draws on the
NCI-ISBI13, I2CVB, and PROMISE12 source datasets assembled for multi-site
segmentation research [13]. The six filename site groups are BIDMC, HK,
I2CVB, ISBI, ISBI_1.5, and UCL. They contribute 89 training patients
(3,005 slices) and 27 testing patients (882 slices).

## References

[1] Z. Zhang, F.S. Yin, J. Liu, et al., ORIGA(-light): an online retinal fundus image database for glaucoma analysis and research, in: 2010 Annual International Conference of the IEEE Engineering in Medicine and Biology Society, 2010, pp. 3065–3068. https://doi.org/10.1109/IEMBS.2010.5626137

[2] J.I. Orlando, H. Fu, J.B. Breda, et al., REFUGE Challenge: a unified framework for evaluating automated methods for glaucoma assessment from fundus photographs, Medical Image Analysis 59 (2020) 101570. https://doi.org/10.1016/j.media.2019.101570

[3] M.N. Bajwa, G.A.P. Singh, W. Neumeier, et al., G1020: a benchmark retinal fundus image dataset for computer-aided glaucoma detection, in: 2020 International Joint Conference on Neural Networks, 2020, pp. 1–7. https://doi.org/10.1109/IJCNN48605.2020.9207664

[4] J. Sivaswamy, S.R. Krishnadas, G.D. Joshi, et al., Drishti-GS: retinal image dataset for optic nerve head segmentation, in: 2014 IEEE 11th International Symposium on Biomedical Imaging, 2014, pp. 53–56. https://doi.org/10.1109/ISBI.2014.6867807

[5] N.C.F. Codella, D. Gutman, M.E. Celebi, et al., Skin lesion analysis toward melanoma detection: a challenge at the 2017 International Symposium on Biomedical Imaging, hosted by the International Skin Imaging Collaboration, in: 2018 IEEE 15th International Symposium on Biomedical Imaging, 2018, pp. 168–172. https://doi.org/10.1109/ISBI.2018.8363547

[6] D.-P. Fan, G.-P. Ji, T. Zhou, et al., PraNet: parallel reverse attention network for polyp segmentation, in: Medical Image Computing and Computer Assisted Intervention, LNCS 12266, Springer, 2020, pp. 263–273. https://doi.org/10.1007/978-3-030-59725-2_26

[7] N. Kumar, R. Verma, D. Anand, et al., A multi-organ nucleus segmentation challenge, IEEE Transactions on Medical Imaging 39 (5) (2020) 1380–1391. https://doi.org/10.1109/TMI.2019.2947628

[8] R. Verma, N. Kumar, A. Patil, et al., MoNuSAC2020: a multi-organ nuclei segmentation and classification challenge, IEEE Transactions on Medical Imaging 40 (12) (2021) 3413–3423. https://doi.org/10.1109/TMI.2021.3085712

[9] J. Gamper, N.A. Koohbanani, K. Benes, et al., PanNuke dataset extension, insights and baselines, arXiv:2003.10778 (2020). https://doi.org/10.48550/arXiv.2003.10778

[10] P. Naylor, M. Laé, F. Reyal, T. Walter, Segmentation of nuclei in histopathology images by deep regression of the distance map, IEEE Transactions on Medical Imaging 38 (2) (2019) 448–459. https://doi.org/10.1109/TMI.2018.2865709

[11] S. Pati, U. Baid, M. Zenk, et al., The Federated Tumor Segmentation (FeTS) Challenge, arXiv:2105.05874 (2021). https://doi.org/10.48550/arXiv.2105.05874

[12] A.E. Kavur, N.S. Gezer, M. Barış, et al., CHAOS Challenge: combined CT-MR healthy abdominal organ segmentation, Medical Image Analysis 69 (2021) 101950. https://doi.org/10.1016/j.media.2020.101950

[13] Q. Liu, C. Chen, J. Qin, et al., FedDG: federated domain generalization on medical image segmentation via episodic learning in continuous frequency space, in: Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2021, pp. 1013–1023. https://doi.org/10.1109/CVPR46437.2021.00107
