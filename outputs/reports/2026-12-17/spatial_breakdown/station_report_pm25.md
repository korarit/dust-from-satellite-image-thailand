# รายงานผลการประเมินรายสถานี (PM25) — Per-Station Breakdown

> Generated: `2026-12-17T14:34:31.154632+00:00`
> Full Per-Station CSV (ทุกสถานี): [`station_metrics_pm25.csv`](station_metrics_pm25.csv)
> Top-15 Ranking Filter: stations with `N >= 30` samples (all stations remain in CSV).

## [v1] `itransformer` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.434** | Mean Station MAE: **6.393** | Median Station RMSE: **7.171**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.41 | **3.688** | 4.930 | 0.7014 | 1.972 | 3.69 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.40 | **3.784** | 5.327 | 0.6146 | 2.298 | 3.78 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.03 | **3.879** | 5.272 | 0.6423 | 1.030 | 3.88 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.30 | **3.889** | 5.079 | 0.5645 | 1.661 | 3.89 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.22 | **3.941** | 5.576 | 0.5376 | 2.040 | 3.94 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 17.04 | **3.982** | 5.050 | 0.4028 | 2.463 | 3.98 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.86 | **3.984** | 5.134 | 0.7835 | -0.478 | 3.98 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.71 | **4.008** | 5.462 | 0.6440 | 1.142 | 4.01 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.39 | **4.024** | 5.195 | 0.7135 | 2.171 | 4.02 / — |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 458 | 20.70 | 21.62 | **4.036** | 5.320 | 0.7674 | 0.918 | 4.04 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 23.61 | **4.076** | 5.382 | 0.8024 | -0.070 | 4.08 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 15.90 | **4.155** | 5.772 | 0.5282 | -1.670 | 4.16 / — |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 454 | 24.15 | 24.97 | **4.248** | 5.994 | 0.7133 | 0.816 | 4.25 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 19.86 | **4.266** | 5.840 | 0.6274 | 2.456 | 4.27 / — |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 490 | 24.60 | 25.23 | **4.278** | 5.825 | 0.7524 | 0.636 | 4.28 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 62.21 | **32.201** | 56.100 | 0.6088 | -15.030 | 32.20 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 50.07 | **20.826** | 41.661 | 0.6563 | -1.745 | 20.83 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 35.98 | **17.617** | 35.149 | 0.6191 | -10.289 | 17.62 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 33.27 | **14.881** | 27.500 | 0.3294 | 11.479 | 14.88 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 47.10 | **14.876** | 25.618 | 0.7920 | -4.133 | 14.88 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.31 | **13.279** | 20.603 | 0.7892 | -5.753 | 13.28 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.91 | **12.973** | 20.251 | 0.7322 | 4.165 | 12.97 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 30.00 | **12.342** | 17.366 | 0.3800 | 7.361 | 12.34 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 44.50 | **11.649** | 15.851 | 0.6524 | 8.040 | 11.65 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.77 | **11.430** | 18.801 | 0.6122 | -4.978 | 11.43 / — |
| `OPENAQ_225586` | Elderly Health Rehabilitation Center | ภาคใต้ | 266 | 11.98 | 22.54 | **11.384** | 13.436 | -6.6626 | 10.563 | 11.38 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 40.39 | **10.840** | 12.669 | -0.8610 | 10.227 | 10.84 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.81 | **10.738** | 18.202 | 0.4406 | 8.504 | 10.74 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 28.96 | **10.688** | 12.532 | 0.0281 | 9.649 | 10.69 / — |
| `OPENAQ_225578` | White Elephant Park | ภาคใต้ | 226 | 11.61 | 21.28 | **10.595** | 11.633 | -3.1839 | 9.668 | 10.60 / — |

## [v1] `itransformer` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.368** | Mean Station MAE: **6.410** | Median Station RMSE: **7.105**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.11 | **3.586** | 4.758 | 0.7186 | 1.672 | 3.69 / 3.48 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.88 | **3.677** | 4.716 | 0.5951 | 1.375 | 3.89 / 3.46 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.56 | **3.752** | 5.017 | 0.6745 | 0.610 | 3.88 / 3.62 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.42 | **3.921** | 5.224 | 0.6616 | 0.909 | 4.01 / 3.83 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 16.85 | **3.939** | 4.933 | 0.4290 | 2.336 | 3.98 / 3.89 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.20 | **3.945** | 5.129 | 0.7230 | 2.023 | 4.02 / 3.86 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.08 | **3.953** | 5.076 | 0.7892 | -0.282 | 3.98 / 3.92 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.89 | **4.001** | 5.351 | 0.6746 | 1.570 | 4.27 / 3.73 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.14 | **4.073** | 5.447 | 0.7984 | -0.563 | 4.08 / 4.07 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.59 | **4.089** | 5.529 | 0.5447 | 2.447 | 3.94 / 4.25 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 902 | 20.65 | 21.47 | **4.094** | 5.409 | 0.7571 | 0.818 | 4.04 / 4.15 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.09 | **4.098** | 5.381 | 0.5915 | 2.873 | 3.78 / 4.46 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.66 | **4.206** | 5.440 | 0.7378 | 0.164 | 4.43 / 3.98 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.77 | **4.206** | 5.604 | 0.6591 | 1.565 | 4.28 / 4.13 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 901 | 24.13 | 24.55 | **4.226** | 5.935 | 0.7171 | 0.419 | 4.25 / 4.20 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 65.72 | **32.434** | 54.792 | 0.6264 | -11.623 | 32.20 / 32.67 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 48.09 | **20.560** | 42.715 | 0.6377 | -3.401 | 20.83 / 20.29 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.84 | **18.026** | 35.113 | 0.6252 | -10.234 | 17.62 / 18.44 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 45.41 | **14.841** | 26.468 | 0.7780 | -5.766 | 14.88 / 14.81 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.56 | **14.828** | 27.745 | 0.3228 | 11.502 | 14.88 / 14.77 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.75 | **13.272** | 20.500 | 0.7929 | -4.829 | 13.28 / 13.27 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.29 | **12.683** | 20.584 | 0.7223 | 3.680 | 12.97 / 12.39 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.42 | **12.231** | 17.176 | 0.3960 | 6.761 | 12.34 / 12.12 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 44.76 | **11.840** | 16.715 | 0.6103 | 8.324 | 11.65 / 12.04 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.46 | **11.749** | 19.558 | 0.5794 | -5.175 | 11.43 / 12.06 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.91 | **11.452** | 13.448 | -0.1188 | 10.640 | 10.69 / 12.23 |
| `OPENAQ_225586` | Elderly Health Rehabilitation Center | ภาคใต้ | 277 | 12.05 | 22.25 | **11.171** | 13.233 | -6.1648 | 10.204 | 11.38 / 6.03 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.49 | **11.081** | 12.290 | -1.8617 | 10.752 | 10.32 / 11.88 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.47 | **11.079** | 12.976 | -0.9360 | 10.492 | 10.84 / 11.32 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.11 | **10.642** | 18.340 | 0.4404 | 7.528 | 10.74 / 10.54 |

## [v1] `itransformer` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.254** | Mean Station MAE: **6.325** | Median Station RMSE: **6.965**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.44 | **3.458** | 4.310 | 0.6319 | 1.079 | — / 3.46 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.79 | **3.482** | 4.576 | 0.7366 | 1.365 | — / 3.48 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.08 | **3.624** | 4.744 | 0.7074 | 0.184 | — / 3.62 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.91 | **3.733** | 4.806 | 0.7263 | 0.675 | — / 3.73 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 22.36 | **3.771** | 5.250 | 0.7448 | -0.120 | — / 3.77 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 21.44 | **3.822** | 5.051 | 0.6335 | 2.551 | — / 3.82 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.12 | **3.829** | 4.962 | 0.6816 | 0.664 | — / 3.83 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.02 | **3.864** | 5.061 | 0.7326 | 1.872 | — / 3.86 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 16.66 | **3.894** | 4.810 | 0.4558 | 2.206 | — / 3.89 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.30 | **3.922** | 5.017 | 0.7949 | -0.084 | — / 3.92 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.43 | **3.970** | 4.797 | -0.0659 | 2.969 | — / 3.97 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 20.96 | **3.979** | 5.148 | 0.7654 | -0.534 | — / 3.98 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.63 | **4.010** | 5.233 | 0.6501 | -0.644 | — / 4.01 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 22.67 | **4.071** | 5.511 | 0.7945 | -1.059 | — / 4.07 |
| `OPENAQ_225668` | Bang Kapi District Office, Bangkok | ภาคกลางและตะวันตก | 449 | 18.09 | 19.51 | **4.090** | 5.208 | 0.7331 | 1.421 | — / 4.09 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 69.24 | **32.666** | 53.453 | 0.6440 | -8.217 | — / 32.67 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 46.07 | **20.288** | 43.764 | 0.6187 | -5.093 | — / 20.29 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.71 | **18.442** | 35.076 | 0.6311 | -10.179 | — / 18.44 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 43.72 | **14.807** | 27.298 | 0.7639 | -7.410 | — / 14.81 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 33.86 | **14.774** | 27.992 | 0.3162 | 11.525 | — / 14.77 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 48.25 | **13.265** | 20.391 | 0.7966 | -3.868 | — / 13.27 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.66 | **12.388** | 20.916 | 0.7121 | 3.189 | — / 12.39 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.87 | **12.227** | 14.319 | -0.2678 | 11.647 | — / 12.23 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.83 | **12.117** | 16.979 | 0.4123 | 6.146 | — / 12.12 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 29.16 | **12.065** | 20.282 | 0.5467 | -5.371 | — / 12.06 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 45.02 | **12.035** | 17.554 | 0.5667 | 8.614 | — / 12.04 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 40.55 | **11.320** | 13.280 | -1.0122 | 10.759 | — / 11.32 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 22.40 | **11.083** | 11.728 | -5.8656 | 10.919 | — / 11.08 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 28.37 | **10.705** | 18.611 | 0.7643 | -0.442 | — / 10.71 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 36.36 | **10.541** | 18.485 | 0.4400 | 6.498 | — / 10.54 |

## [v1] `tabm` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.322** | Mean Station MAE: **7.324** | Median Station RMSE: **8.587**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 14.50 | **4.508** | 5.656 | -0.6613 | 3.386 | 4.51 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.24 | **4.683** | 6.629 | 0.4344 | 0.238 | 4.68 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.77 | **4.763** | 6.928 | 0.1897 | 2.125 | 4.76 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 18.64 | **4.804** | 6.278 | 0.5158 | 3.198 | 4.80 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.42 | **4.805** | 7.208 | 0.2273 | 2.243 | 4.80 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 17.48 | **4.828** | 6.290 | -0.1135 | 2.247 | 4.83 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.52 | **4.836** | 6.580 | 0.5297 | 1.281 | 4.84 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 17.53 | **4.836** | 5.729 | 0.2314 | 2.951 | 4.84 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.80 | **4.851** | 6.489 | 0.4282 | 2.698 | 4.85 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 15.72 | **4.902** | 6.804 | 0.3445 | -1.856 | 4.90 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 24.99 | **5.054** | 7.247 | 0.6973 | -1.597 | 5.05 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.18 | **5.075** | 6.634 | 0.5327 | 1.962 | 5.08 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.47 | **5.160** | 7.350 | 0.5099 | 0.905 | 5.16 / — |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 454 | 24.15 | 23.96 | **5.177** | 7.635 | 0.5348 | -0.193 | 5.18 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 22.12 | **5.195** | 7.183 | 0.4773 | 2.439 | 5.20 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 50.44 | **33.643** | 61.666 | 0.5273 | -26.799 | 33.64 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 41.27 | **22.892** | 51.105 | 0.4828 | -10.541 | 22.89 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 36.33 | **20.244** | 37.593 | 0.5643 | -9.946 | 20.24 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 36.30 | **20.095** | 39.523 | 0.5050 | -14.932 | 20.09 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.04 | **18.749** | 30.541 | 0.5367 | -8.022 | 18.75 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 45.46 | **15.593** | 23.160 | 0.6497 | 7.712 | 15.59 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 31.74 | **14.172** | 24.522 | 0.4667 | 9.954 | 14.17 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 42.38 | **13.652** | 15.442 | -1.7647 | 12.217 | 13.65 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.99 | **12.904** | 21.572 | 0.4894 | -5.754 | 12.90 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.88 | **12.522** | 18.260 | 0.3145 | 5.246 | 12.52 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.28 | **12.151** | 15.757 | 0.6565 | 3.818 | 12.15 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 25.56 | **11.698** | 23.423 | 0.5958 | -2.161 | 11.70 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.04 | **11.694** | 14.003 | -0.2135 | 10.727 | 11.69 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.14 | **11.327** | 15.727 | 0.5824 | 7.834 | 11.33 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 31.60 | **11.262** | 16.054 | 0.6902 | 1.746 | 11.26 / — |

## [v1] `tabm` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.537** | Mean Station MAE: **7.532** | Median Station RMSE: **8.726**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.00 | **4.420** | 6.269 | 0.2847 | 1.493 | 4.76 / 4.07 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 16.34 | **4.587** | 5.811 | 0.0521 | 1.087 | 4.83 / 4.33 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.16 | **4.637** | 6.092 | 0.5388 | 2.728 | 4.80 / 4.46 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.43 | **4.766** | 6.709 | 0.3571 | -1.206 | 4.90 / 4.62 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 17.40 | **4.993** | 6.026 | 0.1477 | 2.884 | 4.84 / 5.15 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 935 | 10.99 | 15.07 | **5.000** | 5.964 | -0.8912 | 4.078 | 4.51 / 5.50 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.68 | **5.007** | 7.047 | 0.2604 | 2.541 | 4.80 / 5.22 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.20 | **5.060** | 6.840 | 0.3948 | 1.246 | 4.68 / 5.44 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.86 | **5.093** | 7.084 | 0.3776 | 2.348 | 5.34 / 4.84 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 902 | 20.65 | 21.86 | **5.095** | 6.946 | 0.5994 | 1.209 | 5.28 / 4.91 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.88 | **5.131** | 6.787 | 0.5000 | 1.674 | 4.84 / 5.43 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.41 | **5.133** | 6.734 | 0.3602 | 3.195 | 4.85 / 5.46 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.99 | **5.201** | 7.213 | 0.3483 | -0.374 | 5.20 / 5.20 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.03 | **5.300** | 7.533 | 0.6699 | -1.441 | 5.05 / 5.55 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.58 | **5.307** | 6.870 | 0.5030 | 2.394 | 5.08 / 5.54 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 50.31 | **36.048** | 64.815 | 0.4772 | -27.035 | 33.64 / 38.45 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.77 | **24.168** | 51.590 | 0.4716 | -9.718 | 22.89 / 25.47 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 35.95 | **21.256** | 39.840 | 0.5175 | -11.126 | 20.24 / 22.29 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 38.71 | **19.641** | 37.785 | 0.5476 | -12.473 | 20.09 / 19.18 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.35 | **19.232** | 30.859 | 0.5307 | -9.231 | 18.75 / 19.74 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 43.33 | **15.414** | 23.197 | 0.6473 | 5.719 | 15.59 / 15.23 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 42.60 | **13.969** | 16.398 | -2.0916 | 12.626 | 13.65 / 14.29 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.38 | **13.428** | 23.410 | 0.5179 | 9.320 | 14.17 / 12.67 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.85 | **12.764** | 21.356 | 0.4985 | -5.784 | 12.90 / 12.62 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.03 | **12.314** | 25.445 | 0.5418 | -3.230 | 11.70 / 12.94 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.57 | **12.270** | 13.931 | -1.6278 | 9.938 | 10.13 / 14.60 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.09 | **12.210** | 17.570 | 0.3680 | 5.426 | 12.52 / 11.89 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 40.00 | **12.166** | 15.880 | 0.6483 | 3.562 | 12.15 / 12.18 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.41 | **11.340** | 13.688 | -0.1590 | 10.139 | 11.69 / 10.98 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 30.44 | **11.125** | 16.359 | 0.6802 | 0.403 | 11.26 / 10.99 |

## [v1] `tabm` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.868** | Mean Station MAE: **7.815** | Median Station RMSE: **8.854**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.20 | **4.065** | 5.506 | 0.3992 | 0.841 | — / 4.07 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 15.15 | **4.335** | 5.263 | 0.2245 | -0.126 | — / 4.33 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.68 | **4.465** | 5.896 | 0.5628 | 2.248 | — / 4.46 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.18 | **4.624** | 6.609 | 0.3704 | -0.527 | — / 4.62 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.95 | **4.837** | 6.593 | 0.4378 | 2.495 | — / 4.84 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 22.09 | **4.906** | 6.607 | 0.6337 | 1.488 | — / 4.91 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 17.27 | **5.153** | 6.316 | 0.0615 | 2.814 | — / 5.15 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.98 | **5.204** | 6.813 | 0.4069 | -0.292 | — / 5.20 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.95 | **5.220** | 6.872 | 0.2954 | 2.855 | — / 5.22 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 54 | 19.07 | 20.18 | **5.324** | 8.806 | -0.1704 | 1.107 | — / 5.32 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.68 | **5.329** | 6.916 | 0.5573 | 2.197 | — / 5.33 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.97 | **5.378** | 7.066 | 0.5930 | 0.590 | — / 5.38 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 19.03 | **5.397** | 6.924 | 0.4319 | 1.789 | — / 5.40 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 472 | 21.59 | 22.51 | **5.418** | 7.918 | 0.7020 | 0.921 | — / 5.42 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 20.24 | **5.426** | 6.988 | 0.4703 | 2.068 | — / 5.43 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 50.19 | **38.453** | 67.817 | 0.4270 | -27.271 | — / 38.45 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 42.28 | **25.471** | 52.081 | 0.4600 | -8.878 | — / 25.47 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 35.56 | **22.286** | 42.005 | 0.4710 | -12.329 | — / 22.29 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 41.63 | **19.736** | 31.186 | 0.5243 | -10.489 | — / 19.74 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.13 | **19.185** | 35.951 | 0.5904 | -9.998 | — / 19.18 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.16 | **15.231** | 23.234 | 0.6448 | 3.699 | — / 15.23 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 42.75 | **14.602** | 16.433 | -2.5575 | 13.320 | — / 14.60 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 42.84 | **14.289** | 17.312 | -2.4198 | 13.041 | — / 14.29 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 24.49 | **12.944** | 27.357 | 0.4907 | -4.323 | — / 12.94 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 45.46 | **12.879** | 17.124 | 0.6884 | 2.916 | — / 12.88 |
| `OPENAQ_225626` | Non-Formal Education Centre, Mea Sot | ภาคเหนือ | 128 | 37.68 | 34.11 | **12.808** | 17.583 | 0.3431 | -3.570 | — / 12.81 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 31.01 | **12.668** | 22.216 | 0.5693 | 8.672 | — / 12.67 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 28.72 | **12.625** | 21.139 | 0.5075 | -5.813 | — / 12.62 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 39.70 | **12.182** | 16.004 | 0.6398 | 3.300 | — / 12.18 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.30 | **11.888** | 16.832 | 0.4224 | 5.611 | — / 11.89 |

## [v1] `temporal_ir_net` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.216** | Mean Station MAE: **6.156** | Median Station RMSE: **7.014**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 14.42 | **2.669** | 3.418 | 0.4805 | -0.028 | 2.67 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.45 | **3.558** | 4.943 | 0.5874 | 0.808 | 3.56 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.09 | **3.694** | 4.550 | 0.5151 | 1.514 | 3.69 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.17 | **3.768** | 5.075 | 0.7885 | -0.163 | 3.77 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.21 | **3.789** | 5.202 | 0.7600 | -0.298 | 3.79 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.05 | **3.811** | 5.554 | 0.8222 | -0.532 | 3.81 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.63 | **3.812** | 5.120 | 0.7344 | 0.948 | 3.81 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.09 | **3.845** | 5.299 | 0.6650 | 1.517 | 3.85 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.83 | **3.912** | 5.050 | 0.7292 | 1.618 | 3.91 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.42 | **4.012** | 5.498 | 0.6109 | -0.586 | 4.01 / — |
| `OPENAQ_225689` | Phutthamonthon 1 - Borommaratchachonnani Intersection | ภาคกลางและตะวันตก | 490 | 21.80 | 23.00 | **4.045** | 5.538 | 0.7725 | 1.200 | 4.04 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 23.97 | **4.056** | 5.584 | 0.7873 | 0.288 | 4.06 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.64 | **4.073** | 5.289 | 0.6201 | 2.545 | 4.07 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.66 | **4.086** | 5.481 | 0.6737 | 1.416 | 4.09 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 24.80 | **4.093** | 5.562 | 0.6959 | 2.107 | 4.09 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 57.25 | **29.277** | 54.704 | 0.6280 | -19.984 | 29.28 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 49.73 | **19.596** | 40.709 | 0.6718 | -2.082 | 19.60 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 40.09 | **17.507** | 32.094 | 0.6825 | -6.182 | 17.51 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 33.68 | **13.881** | 26.231 | 0.3898 | 11.889 | 13.88 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 47.50 | **13.375** | 22.490 | 0.8397 | -3.725 | 13.38 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 31.36 | **12.840** | 15.025 | -0.3970 | 12.040 | 12.84 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 42.79 | **12.694** | 20.403 | 0.7282 | 5.046 | 12.69 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 46.29 | **12.625** | 17.929 | 0.5552 | 9.830 | 12.62 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 47.89 | **12.292** | 18.259 | 0.8344 | -3.178 | 12.29 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.71 | **11.187** | 19.160 | 0.5972 | -6.037 | 11.19 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 30.28 | **11.053** | 17.507 | 0.7742 | 2.561 | 11.05 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.84 | **10.854** | 15.543 | 0.5033 | 5.209 | 10.85 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 21.05 | **10.544** | 12.202 | -2.1958 | 10.544 | 10.54 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 36.54 | **9.879** | 17.431 | 0.4870 | 7.231 | 9.88 / — |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 464 | 22.41 | 25.42 | **9.378** | 29.905 | 0.0506 | 3.009 | 9.38 / — |

## [v1] `temporal_ir_net` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.332** | Mean Station MAE: **6.286** | Median Station RMSE: **7.179**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.80 | **3.143** | 3.974 | 0.2835 | 1.342 | 2.67 / 3.62 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.22 | **3.486** | 4.744 | 0.5904 | 0.718 | 3.56 / 3.41 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.23 | **3.874** | 5.148 | 0.7832 | -0.129 | 3.77 / 3.98 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.35 | **3.905** | 4.993 | 0.6901 | 1.919 | 4.27 / 3.53 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.96 | **3.923** | 5.204 | 0.6641 | 1.448 | 3.85 / 4.00 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.77 | **3.997** | 5.078 | 0.7284 | 1.585 | 3.91 / 4.08 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.24 | **4.001** | 5.351 | 0.7463 | -0.264 | 3.79 / 4.21 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.02 | **4.094** | 5.849 | 0.8010 | -1.452 | 3.81 / 4.38 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 21.04 | **4.123** | 5.453 | 0.6967 | 1.435 | 3.81 / 4.44 |
| `OPENAQ_225689` | Phutthamonthon 1 - Borommaratchachonnani Intersection | ภาคกลางและตะวันตก | 977 | 21.89 | 23.09 | **4.168** | 5.592 | 0.7710 | 1.203 | 4.04 / 4.29 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.89 | **4.175** | 5.511 | 0.6987 | 1.322 | 4.09 / 4.26 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.93 | **4.175** | 5.563 | 0.7171 | 1.395 | 4.20 / 4.15 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.45 | **4.190** | 5.598 | 0.5946 | -0.500 | 4.01 / 4.37 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.70 | **4.197** | 5.425 | 0.6656 | 1.382 | 4.15 / 4.24 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.41 | **4.204** | 5.690 | 0.7800 | -0.298 | 4.06 / 4.35 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.14 | **30.584** | 56.150 | 0.6076 | -21.209 | 29.28 / 31.89 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 46.53 | **19.161** | 42.345 | 0.6440 | -4.959 | 19.60 / 18.72 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 40.10 | **17.284** | 32.018 | 0.6884 | -6.971 | 17.51 / 17.06 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 46.34 | **13.677** | 23.901 | 0.8190 | -4.836 | 13.38 / 13.98 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.42 | **13.506** | 26.018 | 0.4045 | 11.364 | 13.88 / 13.12 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.29 | **12.907** | 20.456 | 0.7938 | -5.290 | 12.29 / 13.55 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 31.28 | **12.738** | 14.940 | -0.3807 | 12.011 | 12.84 / 12.63 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.73 | **12.279** | 20.356 | 0.7284 | 5.125 | 12.69 / 11.86 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 37.72 | **12.013** | 13.642 | -2.5259 | 11.985 | 11.33 / 12.73 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 45.46 | **11.915** | 16.360 | 0.6267 | 9.029 | 12.62 / 11.19 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.16 | **11.717** | 20.132 | 0.5543 | -5.481 | 11.19 / 12.24 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.62 | **11.136** | 15.749 | 0.4922 | 5.961 | 10.85 / 11.43 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 29.66 | **10.637** | 17.848 | 0.7746 | 1.404 | 11.05 / 10.21 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 20.87 | **10.353** | 11.793 | -1.8600 | 10.353 | 10.54 / 10.14 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 909 | 23.46 | 25.27 | **9.999** | 35.554 | 0.0388 | 1.811 | 9.38 / 10.65 |

## [v1] `temporal_ir_net` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.508** | Mean Station MAE: **6.360** | Median Station RMSE: **7.213**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 15.98 | **3.412** | 4.528 | 0.5936 | 0.625 | — / 3.41 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.48 | **3.534** | 4.583 | 0.7358 | 1.057 | — / 3.53 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.18 | **3.618** | 4.460 | 0.0783 | 2.711 | — / 3.62 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.29 | **3.982** | 5.221 | 0.7778 | -0.095 | — / 3.98 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.83 | **4.005** | 5.103 | 0.6632 | 1.375 | — / 4.00 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.70 | **4.083** | 5.107 | 0.7277 | 1.552 | — / 4.08 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.52 | **4.146** | 5.511 | 0.7189 | 1.042 | — / 4.15 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.21 | **4.147** | 5.553 | 0.7183 | 0.513 | — / 4.15 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 21.39 | **4.173** | 5.313 | 0.5943 | 2.505 | — / 4.17 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 21.27 | **4.213** | 5.498 | 0.7324 | -0.229 | — / 4.21 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.12 | **4.219** | 5.425 | 0.7283 | 0.904 | — / 4.22 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.35 | **4.230** | 5.598 | 0.8254 | 1.238 | — / 4.23 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.35 | **4.243** | 5.395 | 0.6551 | 1.110 | — / 4.24 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 22.97 | **4.258** | 5.458 | 0.7015 | 0.529 | — / 4.26 |
| `OPENAQ_225689` | Phutthamonthon 1 - Borommaratchachonnani Intersection | ภาคกลางและตะวันตก | 487 | 21.98 | 23.18 | **4.292** | 5.646 | 0.7694 | 1.205 | — / 4.29 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 55.02 | **31.891** | 57.559 | 0.5872 | -22.435 | — / 31.89 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 43.27 | **18.717** | 43.952 | 0.6154 | -7.896 | — / 18.72 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 40.11 | **17.057** | 31.942 | 0.6941 | -7.776 | — / 17.06 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 45.18 | **13.981** | 25.243 | 0.7981 | -5.954 | — / 13.98 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.63 | **13.548** | 22.516 | 0.7520 | -7.491 | — / 13.55 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 33.17 | **13.123** | 25.799 | 0.4192 | 10.828 | — / 13.12 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 31.21 | **12.635** | 14.853 | -0.3641 | 11.982 | — / 12.63 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 29.60 | **12.242** | 21.052 | 0.5116 | -4.930 | — / 12.24 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 42.67 | **11.857** | 20.307 | 0.7286 | 5.205 | — / 11.86 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.42 | **11.426** | 15.958 | 0.4808 | 6.735 | — / 11.43 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 44.62 | **11.190** | 14.584 | 0.7009 | 8.210 | — / 11.19 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 25.11 | **10.646** | 40.617 | 0.0307 | 0.562 | — / 10.65 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 29.03 | **10.212** | 18.189 | 0.7749 | 0.221 | — / 10.21 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 20.66 | **10.142** | 11.324 | -1.5197 | 10.142 | — / 10.14 |
| `OPENAQ_225626` | Non-Formal Education Centre, Mea Sot | ภาคเหนือ | 128 | 37.68 | 37.22 | **9.108** | 12.155 | 0.6860 | -0.463 | — / 9.11 |

## [v1] `tft_lite` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.436** | Mean Station MAE: **6.308** | Median Station RMSE: **7.354**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.95 | **3.710** | 4.898 | 0.7053 | 1.513 | 3.71 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.54 | **3.710** | 5.080 | 0.6921 | 0.966 | 3.71 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 17.78 | **3.861** | 4.748 | -0.0026 | 3.329 | 3.86 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.45 | **4.037** | 5.450 | 0.6755 | 1.040 | 4.04 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.06 | **4.047** | 5.395 | 0.5086 | 1.415 | 4.05 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.99 | **4.069** | 5.467 | 0.6153 | -0.019 | 4.07 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.71 | **4.081** | 5.544 | 0.5429 | 1.536 | 4.08 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 24.64 | **4.120** | 5.675 | 0.7249 | -0.559 | 4.12 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.20 | **4.135** | 5.478 | 0.7536 | -1.135 | 4.13 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.57 | **4.158** | 4.952 | 0.4258 | 1.994 | 4.16 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 25.09 | **4.163** | 5.831 | 0.8040 | -1.490 | 4.16 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 22.73 | **4.224** | 5.846 | 0.6913 | 0.141 | 4.22 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.24 | **4.271** | 5.671 | 0.7083 | 0.676 | 4.27 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 23.89 | **4.289** | 5.849 | 0.5794 | -0.573 | 4.29 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.69 | **4.291** | 5.480 | 0.7336 | 0.187 | 4.29 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 57.16 | **29.249** | 54.002 | 0.6375 | -20.074 | 29.25 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 50.40 | **18.625** | 37.894 | 0.7157 | -1.421 | 18.62 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 37.01 | **16.654** | 30.327 | 0.1844 | 15.221 | 16.65 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 44.01 | **16.023** | 27.919 | 0.7597 | -2.268 | 16.02 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 47.86 | **14.954** | 20.835 | 0.7165 | 10.118 | 14.95 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 47.10 | **14.484** | 24.616 | 0.8080 | -4.128 | 14.48 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 46.11 | **13.530** | 21.849 | 0.7629 | -4.952 | 13.53 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.58 | **11.811** | 16.605 | 0.4331 | 6.946 | 11.81 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 30.44 | **11.576** | 18.392 | 0.6288 | -4.307 | 11.58 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.91 | **11.371** | 13.611 | -0.1464 | 10.594 | 11.37 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.50 | **10.869** | 19.026 | 0.7333 | 0.781 | 10.87 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 43.52 | **10.581** | 14.620 | 0.7042 | 7.058 | 10.58 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.70 | **9.775** | 16.091 | 0.5628 | 6.397 | 9.78 / — |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 464 | 22.41 | 26.66 | **9.519** | 30.091 | 0.0387 | 4.258 | 9.52 / — |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 486 | 27.17 | 21.22 | **9.153** | 13.745 | 0.4716 | -5.949 | 9.15 / — |

## [v1] `tft_lite` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.548** | Mean Station MAE: **6.356** | Median Station RMSE: **7.375**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.41 | **3.471** | 4.599 | 0.7372 | 0.979 | 3.71 / 3.23 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.91 | **3.563** | 4.545 | 0.0625 | 2.456 | 3.86 / 3.27 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.71 | **3.652** | 5.011 | 0.6887 | 1.192 | 3.71 / 3.59 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.55 | **3.762** | 4.958 | 0.5526 | 1.052 | 4.05 / 3.47 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.34 | **3.995** | 5.244 | 0.6874 | 1.023 | 4.04 / 3.95 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 24.61 | **4.015** | 5.454 | 0.7435 | -0.593 | 4.12 / 3.91 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.88 | **4.096** | 5.421 | 0.7595 | -1.475 | 4.13 / 4.06 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.76 | **4.120** | 5.138 | 0.7220 | 1.577 | 4.32 / 3.92 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.51 | **4.134** | 5.342 | 0.7471 | 0.011 | 4.29 / 3.98 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.13 | **4.158** | 5.609 | 0.5314 | 1.989 | 4.08 / 4.24 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.54 | **4.195** | 5.673 | 0.5970 | -0.829 | 4.29 / 4.10 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 24.23 | **4.227** | 5.584 | 0.6907 | 1.671 | 4.48 / 3.97 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 16.75 | **4.248** | 5.066 | 0.3978 | 2.238 | 4.16 / 4.34 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.32 | **4.257** | 5.774 | 0.8061 | -1.153 | 4.16 / 4.35 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.87 | **4.258** | 5.659 | 0.7145 | 1.181 | 4.27 / 4.25 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.74 | **29.167** | 53.441 | 0.6446 | -19.607 | 29.25 / 29.09 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 49.00 | **19.622** | 40.829 | 0.6690 | -2.492 | 18.62 / 20.64 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 37.12 | **16.377** | 30.713 | 0.1702 | 15.062 | 16.65 / 16.09 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 42.49 | **16.371** | 29.260 | 0.7397 | -4.582 | 16.02 / 16.73 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 48.19 | **14.679** | 24.374 | 0.8117 | -2.988 | 14.48 / 14.88 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.54 | **13.843** | 22.483 | 0.7509 | -6.038 | 13.53 / 14.17 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.29 | **13.543** | 20.249 | 0.7312 | 7.686 | 14.95 / 12.11 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.30 | **11.883** | 19.283 | 0.5911 | -4.337 | 11.58 / 12.19 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.02 | **11.584** | 16.409 | 0.4488 | 6.366 | 11.81 / 11.35 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.83 | **11.455** | 13.809 | -0.1795 | 10.559 | 11.37 / 11.54 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.92 | **10.997** | 18.003 | 0.4607 | 8.343 | 9.78 / 12.29 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.36 | **10.531** | 12.365 | -1.8967 | 9.618 | 13.03 / 7.90 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 29.14 | **10.449** | 18.232 | 0.7648 | 0.879 | 10.87 / 10.02 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.69 | **10.178** | 13.821 | 0.7336 | 6.258 | 10.58 / 9.77 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.32 | **9.707** | 12.208 | -0.3706 | -8.968 | 9.64 / 9.77 |

## [v1] `tft_lite` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.463** | Mean Station MAE: **6.380** | Median Station RMSE: **7.295**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 15.86 | **3.226** | 4.272 | 0.7705 | 0.433 | — / 3.23 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 16.05 | **3.265** | 4.333 | 0.1302 | 1.583 | — / 3.27 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.04 | **3.468** | 4.462 | 0.6056 | 0.679 | — / 3.47 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.88 | **3.591** | 4.937 | 0.6847 | 1.428 | — / 3.59 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.57 | **3.907** | 5.218 | 0.7628 | -0.628 | — / 3.91 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.60 | **3.920** | 4.970 | 0.7421 | 1.453 | — / 3.92 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.24 | **3.953** | 5.028 | 0.7004 | 1.006 | — / 3.95 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 23.89 | **3.969** | 5.309 | 0.7176 | 1.451 | — / 3.97 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 21.33 | **3.976** | 5.200 | 0.7607 | -0.166 | — / 3.98 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.60 | **3.984** | 5.268 | 0.7438 | 1.389 | — / 3.98 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.36 | **3.997** | 5.377 | 0.7359 | 0.667 | — / 4.00 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 20.33 | **4.027** | 5.340 | 0.7061 | 0.743 | — / 4.03 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.56 | **4.058** | 5.364 | 0.7655 | -1.817 | — / 4.06 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 21.01 | **4.092** | 5.293 | 0.8439 | 1.894 | — / 4.09 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.18 | **4.099** | 5.486 | 0.6155 | -1.090 | — / 4.10 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 58.32 | **29.086** | 52.875 | 0.6517 | -19.140 | — / 29.09 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 47.58 | **20.640** | 43.623 | 0.6211 | -3.587 | — / 20.64 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 40.95 | **16.725** | 30.565 | 0.7199 | -6.940 | — / 16.73 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 37.24 | **16.095** | 31.101 | 0.1559 | 14.901 | — / 16.09 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 49.29 | **14.876** | 24.128 | 0.8155 | -1.841 | — / 14.88 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.95 | **14.168** | 23.124 | 0.7385 | -7.170 | — / 14.17 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 40.26 | **12.285** | 19.821 | 0.3561 | 10.396 | — / 12.29 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 30.16 | **12.188** | 20.128 | 0.5535 | -4.365 | — / 12.19 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 42.69 | **12.113** | 19.636 | 0.7463 | 5.220 | — / 12.11 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 29.75 | **11.541** | 14.007 | -0.2131 | 10.523 | — / 11.54 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.45 | **11.350** | 16.205 | 0.4647 | 5.771 | — / 11.35 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 39.59 | **10.588** | 12.596 | -0.8104 | 9.795 | — / 10.59 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 33.79 | **10.446** | 16.970 | 0.3608 | 4.481 | — / 10.45 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 29.79 | **10.019** | 17.383 | 0.7944 | 0.979 | — / 10.02 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 41.85 | **9.767** | 12.954 | 0.7640 | 5.442 | — / 9.77 |

## [v2] `ir_hybrid` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.219** | Mean Station MAE: **6.157** | Median Station RMSE: **6.973**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 13.97 | **2.764** | 3.485 | 0.4601 | -0.480 | 2.76 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.16 | **3.630** | 4.936 | 0.7093 | 0.584 | 3.63 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.49 | **3.815** | 4.936 | 0.5887 | 1.848 | 3.81 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 25.95 | **3.847** | 5.357 | 0.8346 | -0.630 | 3.85 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.61 | **3.934** | 5.101 | 0.7158 | 1.203 | 3.93 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.25 | **3.947** | 5.388 | 0.6264 | -0.758 | 3.95 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.45 | **3.957** | 5.584 | 0.6719 | 0.946 | 3.96 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 23.68 | **3.982** | 5.415 | 0.6395 | -0.785 | 3.98 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.20 | **3.997** | 5.168 | 0.7807 | -0.133 | 4.00 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.04 | **4.001** | 5.135 | 0.6419 | 1.939 | 4.00 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.57 | **4.006** | 5.118 | 0.7218 | 1.352 | 4.01 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.45 | **4.049** | 4.808 | 0.4586 | 1.867 | 4.05 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 16.38 | **4.072** | 5.115 | 0.5765 | 1.401 | 4.07 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 20.74 | **4.073** | 5.503 | 0.7314 | -0.771 | 4.07 / — |
| `OPENAQ_225691` | Ma Charean Roadside, Petcha Kasem 8, Nong Khaem | ภาคกลางและตะวันตก | 490 | 23.68 | 23.82 | **4.104** | 5.650 | 0.7722 | 0.142 | 4.10 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.64 | **31.012** | 56.936 | 0.5970 | -18.597 | 31.01 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 50.29 | **23.589** | 45.603 | 0.5882 | -1.521 | 23.59 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 39.78 | **17.691** | 33.365 | 0.6568 | -6.489 | 17.69 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 45.47 | **15.306** | 26.625 | 0.7754 | -5.761 | 15.31 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 49.38 | **12.883** | 18.908 | 0.8224 | -1.685 | 12.88 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 31.29 | **12.654** | 23.044 | 0.5291 | 9.504 | 12.65 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.31 | **12.583** | 20.263 | 0.7319 | 3.564 | 12.58 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.75 | **12.303** | 14.612 | -0.3213 | 11.434 | 12.30 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 22.36 | **11.858** | 13.215 | -2.7485 | 11.858 | 11.86 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.18 | **11.363** | 16.098 | 0.4673 | 6.543 | 11.36 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 45.02 | **11.162** | 15.308 | 0.6758 | 8.557 | 11.16 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.30 | **11.033** | 18.545 | 0.6226 | -5.442 | 11.03 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 27.61 | **10.435** | 18.775 | 0.7403 | -0.105 | 10.44 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 39.91 | **10.360** | 12.230 | -0.7342 | 9.744 | 10.36 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 36.82 | **9.923** | 16.667 | 0.5310 | 7.509 | 9.92 / — |

## [v2] `ir_hybrid` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.352** | Mean Station MAE: **6.286** | Median Station RMSE: **7.129**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.56 | **3.155** | 3.942 | 0.2948 | 1.103 | 2.76 / 3.54 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.11 | **3.599** | 4.772 | 0.5855 | 1.608 | 3.81 / 3.38 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.76 | **3.700** | 4.793 | 0.7146 | 1.325 | 4.14 / 3.25 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.25 | **3.747** | 4.967 | 0.6940 | 0.738 | 3.63 / 3.87 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.60 | **3.933** | 5.571 | 0.8195 | -0.875 | 3.85 / 4.02 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.37 | **3.983** | 5.099 | 0.7044 | 1.048 | 3.93 / 4.03 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.59 | **4.053** | 5.148 | 0.7209 | 1.404 | 4.01 / 4.10 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.09 | **4.067** | 5.287 | 0.7714 | -0.273 | 4.00 / 4.14 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.33 | **4.088** | 5.501 | 0.6086 | -0.616 | 3.95 / 4.23 |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 342 | 22.02 | 23.15 | **4.143** | 5.750 | 0.6734 | 1.127 | 3.96 / 5.83 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.41 | **4.195** | 5.287 | 0.6057 | 2.193 | 4.00 / 4.42 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.58 | **4.207** | 5.653 | 0.5998 | -0.784 | 3.98 / 4.44 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.12 | **4.215** | 5.574 | 0.7247 | -0.379 | 4.07 / 4.36 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 22.77 | **4.221** | 5.710 | 0.7784 | -0.933 | 4.11 / 4.34 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.42 | **4.222** | 5.565 | 0.6927 | 0.852 | 4.15 / 4.29 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.56 | **31.099** | 56.773 | 0.5989 | -19.789 | 31.01 / 31.18 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 47.89 | **21.721** | 45.061 | 0.5969 | -3.599 | 23.59 / 19.81 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 39.29 | **17.782** | 33.282 | 0.6633 | -7.781 | 17.69 / 17.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 45.28 | **14.442** | 25.526 | 0.7935 | -5.898 | 15.31 / 13.57 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.01 | **12.948** | 25.065 | 0.4473 | 9.950 | 12.65 / 13.25 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 48.16 | **12.494** | 19.158 | 0.8191 | -3.425 | 12.88 / 12.09 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.14 | **12.468** | 20.660 | 0.7202 | 3.539 | 12.58 / 12.35 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.77 | **12.362** | 14.707 | -0.3379 | 11.495 | 12.30 / 12.42 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 39.05 | **11.707** | 19.422 | 0.3724 | 9.471 | 9.92 / 13.59 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.06 | **11.422** | 16.256 | 0.4590 | 6.397 | 11.36 / 11.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.77 | **11.139** | 18.687 | 0.6160 | -5.865 | 11.03 / 11.24 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.36 | **10.898** | 13.471 | -1.0864 | 10.386 | 10.36 / 11.44 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.87 | **10.618** | 14.394 | 0.7110 | 7.439 | 11.16 / 10.06 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 20.80 | **10.287** | 11.591 | -1.7628 | 10.287 | 11.86 / 8.55 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.50 | **10.142** | 11.676 | -1.5830 | 9.763 | 10.84 / 9.41 |

## [v2] `ir_hybrid` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.532** | Mean Station MAE: **6.377** | Median Station RMSE: **7.229**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 15.76 | **3.250** | 4.254 | 0.7724 | 0.327 | — / 3.25 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.72 | **3.375** | 4.596 | 0.5813 | 1.360 | — / 3.38 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.15 | **3.545** | 4.352 | 0.1226 | 2.685 | — / 3.54 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.35 | **3.869** | 5.000 | 0.6766 | 0.899 | — / 3.87 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 25.24 | **4.021** | 5.780 | 0.8038 | -1.124 | — / 4.02 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.13 | **4.031** | 5.098 | 0.6920 | 0.891 | — / 4.03 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.52 | **4.035** | 5.336 | 0.7364 | 1.041 | — / 4.04 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.61 | **4.101** | 5.179 | 0.7199 | 1.458 | — / 4.10 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.97 | **4.137** | 5.404 | 0.7620 | -0.413 | — / 4.14 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 15.40 | **4.227** | 5.935 | 0.4924 | -2.302 | — / 4.23 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.42 | **4.231** | 5.613 | 0.5904 | -0.471 | — / 4.23 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.14 | **4.243** | 5.496 | 0.7212 | 0.926 | — / 4.24 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 17.45 | **4.258** | 5.634 | 0.3659 | 2.333 | — / 4.26 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 22.83 | **4.290** | 5.628 | 0.6827 | 0.388 | — / 4.29 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 471 | 19.53 | 21.05 | **4.302** | 5.648 | 0.6723 | 1.522 | — / 4.30 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.48 | **31.185** | 56.608 | 0.6007 | -20.980 | — / 31.18 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 45.44 | **19.813** | 44.500 | 0.6057 | -5.721 | — / 19.81 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 38.79 | **17.876** | 33.197 | 0.6696 | -9.097 | — / 17.88 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 41.40 | **13.588** | 21.956 | 0.2099 | 11.540 | — / 13.59 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 45.10 | **13.571** | 24.371 | 0.8118 | -6.035 | — / 13.57 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 32.74 | **13.249** | 26.975 | 0.3650 | 10.405 | — / 13.25 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.78 | **12.422** | 14.802 | -0.3548 | 11.557 | — / 12.42 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.98 | **12.352** | 21.055 | 0.7083 | 3.512 | — / 12.35 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.88 | **12.090** | 19.415 | 0.8156 | -5.236 | — / 12.09 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 26.75 | **11.537** | 40.737 | 0.0250 | 2.201 | — / 11.54 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.93 | **11.482** | 16.417 | 0.4506 | 6.247 | — / 11.48 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 40.83 | **11.442** | 14.620 | -1.4389 | 11.034 | — / 11.44 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 28.25 | **11.244** | 18.826 | 0.6094 | -6.285 | — / 11.24 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 42.70 | **10.062** | 13.396 | 0.7476 | 6.295 | — / 10.06 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 38.74 | **9.393** | 10.368 | -0.4161 | 9.315 | — / 9.39 |

## [v2] `ir_pinball` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.219** | Mean Station MAE: **6.138** | Median Station RMSE: **7.103**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 14.80 | **2.440** | 3.190 | 0.5475 | 0.349 | 2.44 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.86 | **3.795** | 5.111 | 0.6883 | 1.292 | 3.79 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.45 | **3.823** | 5.278 | 0.5297 | 1.808 | 3.82 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 16.54 | **3.847** | 4.926 | 0.6072 | 1.560 | 3.85 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.50 | **3.868** | 5.154 | 0.7098 | 1.089 | 3.87 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 25.22 | **3.885** | 5.502 | 0.8255 | -1.367 | 3.88 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.79 | **3.890** | 5.015 | 0.7330 | 1.571 | 3.89 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.25 | **3.892** | 5.343 | 0.6326 | -0.751 | 3.89 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.09 | **3.907** | 5.191 | 0.7787 | -0.246 | 3.91 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 20.82 | **3.951** | 5.345 | 0.7466 | -0.690 | 3.95 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 23.63 | **4.065** | 5.501 | 0.6280 | -0.830 | 4.07 / — |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 22.12 | 21.96 | **4.091** | 5.581 | 0.7564 | -0.156 | 4.09 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.88 | **4.108** | 5.728 | 0.6547 | 1.381 | 4.11 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.67 | **4.120** | 5.411 | 0.6820 | 1.431 | 4.12 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 17.14 | **4.162** | 5.000 | 0.4145 | 2.562 | 4.16 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 57.21 | **29.461** | 53.104 | 0.6494 | -20.022 | 29.46 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 47.87 | **18.873** | 40.821 | 0.6700 | -3.947 | 18.87 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 38.49 | **16.711** | 31.481 | 0.6945 | -7.780 | 16.71 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.50 | **14.065** | 22.566 | 0.7471 | -5.566 | 14.06 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 44.82 | **13.344** | 22.670 | 0.8371 | -6.407 | 13.34 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.92 | **13.230** | 26.160 | 0.3932 | 11.131 | 13.23 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 23.37 | **12.874** | 14.312 | -3.3965 | 12.866 | 12.87 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 46.31 | **12.283** | 16.711 | 0.6136 | 9.854 | 12.28 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.55 | **11.961** | 14.146 | -0.2383 | 11.236 | 11.96 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 42.52 | **11.668** | 19.694 | 0.7467 | 4.780 | 11.67 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 30.04 | **10.883** | 17.804 | 0.6522 | -4.708 | 10.88 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.08 | **10.690** | 15.415 | 0.5115 | 5.447 | 10.69 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 39.97 | **10.089** | 11.866 | -0.6326 | 9.808 | 10.09 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 36.46 | **10.006** | 16.779 | 0.5247 | 7.148 | 10.01 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 31.46 | **9.016** | 15.041 | 0.4953 | 1.931 | 9.02 / — |

## [v2] `ir_pinball` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.385** | Mean Station MAE: **6.288** | Median Station RMSE: **7.123**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.95 | **2.992** | 3.792 | 0.3474 | 1.497 | 2.44 / 3.54 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.28 | **3.737** | 5.089 | 0.5285 | 1.777 | 3.82 / 3.65 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.61 | **3.785** | 4.988 | 0.6914 | 1.100 | 3.79 / 3.77 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.47 | **3.880** | 5.520 | 0.8228 | -1.006 | 3.88 / 3.88 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.22 | **3.930** | 5.172 | 0.7812 | -0.141 | 3.91 / 3.95 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.86 | **4.009** | 5.104 | 0.7257 | 1.676 | 3.89 / 4.13 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.58 | **4.023** | 5.285 | 0.6529 | 2.143 | 4.27 / 3.77 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.71 | **4.031** | 5.192 | 0.6936 | 1.392 | 3.87 / 4.20 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.11 | **4.047** | 5.377 | 0.7439 | -0.390 | 3.95 / 4.14 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.78 | **4.105** | 5.542 | 0.6153 | -0.591 | 4.07 / 4.15 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.80 | **4.114** | 5.452 | 0.6156 | -0.145 | 3.89 / 4.34 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.08 | **4.199** | 5.893 | 0.5041 | -1.555 | 4.31 / 4.08 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.25 | **4.240** | 5.310 | 0.5332 | 2.283 | 3.85 / 4.63 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 24.04 | **4.243** | 5.578 | 0.6913 | 1.478 | 4.21 / 4.27 |
| `OPENAQ_225643` | Bangkok University Rangsit Campus | ภาคกลางและตะวันตก | 911 | 26.43 | 25.39 | **4.255** | 5.816 | 0.7655 | -1.046 | 4.26 / 4.25 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 58.20 | **29.700** | 53.411 | 0.6450 | -19.147 | 29.46 / 29.94 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 46.85 | **18.638** | 41.088 | 0.6648 | -4.640 | 18.87 / 18.40 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 39.63 | **17.069** | 31.692 | 0.6947 | -7.439 | 16.71 / 17.43 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.97 | **14.010** | 28.090 | 0.3059 | 11.913 | 13.23 / 14.81 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 47.15 | **13.420** | 21.285 | 0.7767 | -4.430 | 14.06 / 12.75 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 44.50 | **13.324** | 22.932 | 0.8334 | -6.683 | 13.34 / 13.30 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 46.76 | **12.654** | 17.099 | 0.5922 | 10.325 | 12.28 / 13.03 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 42.02 | **12.187** | 14.453 | -1.4016 | 12.045 | 10.09 / 14.31 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.61 | **12.092** | 14.307 | -0.2662 | 11.342 | 11.96 / 12.22 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 22.59 | **12.076** | 13.411 | -2.6987 | 12.072 | 12.87 / 11.19 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.38 | **11.913** | 20.455 | 0.7257 | 3.775 | 11.67 / 12.16 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.99 | **11.595** | 16.348 | 0.4529 | 7.335 | 10.69 / 12.52 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.06 | **11.254** | 18.780 | 0.6122 | -4.580 | 10.88 / 11.62 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.30 | **10.421** | 11.848 | -1.6597 | 9.559 | 8.88 / 12.04 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 36.07 | **9.792** | 16.956 | 0.5217 | 6.493 | 10.01 / 9.57 |

## [v2] `ir_pinball` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.504** | Mean Station MAE: **6.414** | Median Station RMSE: **7.167**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.11 | **3.545** | 4.311 | 0.1388 | 2.644 | — / 3.54 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.10 | **3.649** | 4.887 | 0.5267 | 1.745 | — / 3.65 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.30 | **3.772** | 4.771 | 0.7137 | 1.870 | — / 3.77 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.35 | **3.774** | 4.856 | 0.6950 | 0.899 | — / 3.77 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 25.73 | **3.875** | 5.538 | 0.8199 | -0.638 | — / 3.88 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.35 | **3.953** | 5.153 | 0.7836 | -0.034 | — / 3.95 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.33 | **4.022** | 5.254 | 0.7445 | 0.849 | — / 4.02 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.49 | **4.080** | 5.791 | 0.5167 | -1.210 | — / 4.08 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.93 | **4.130** | 5.194 | 0.7183 | 1.783 | — / 4.13 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 21.41 | **4.144** | 5.409 | 0.7411 | -0.089 | — / 4.14 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.92 | **4.146** | 5.584 | 0.6016 | -0.346 | — / 4.15 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.16 | **4.187** | 5.552 | 0.7314 | -1.042 | — / 4.19 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.93 | **4.196** | 5.230 | 0.6759 | 1.698 | — / 4.20 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.20 | **4.205** | 5.431 | 0.7277 | 0.985 | — / 4.21 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.98 | **4.231** | 5.400 | 0.8375 | 1.869 | — / 4.23 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 59.19 | **29.939** | 53.717 | 0.6405 | -18.272 | — / 29.94 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 45.81 | **18.398** | 41.360 | 0.6594 | -5.348 | — / 18.40 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 40.79 | **17.433** | 31.906 | 0.6948 | -7.091 | — / 17.43 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 35.05 | **14.808** | 29.934 | 0.2181 | 12.712 | — / 14.81 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 44.10 | **14.311** | 16.667 | -2.1698 | 14.310 | — / 14.31 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 44.17 | **13.304** | 23.192 | 0.8296 | -6.960 | — / 13.30 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 47.21 | **13.033** | 17.486 | 0.5700 | 10.807 | — / 13.03 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 48.87 | **12.748** | 19.863 | 0.8070 | -3.247 | — / 12.75 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 31.96 | **12.524** | 17.254 | 0.3931 | 9.274 | — / 12.52 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.67 | **12.225** | 14.470 | -0.2946 | 11.450 | — / 12.22 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.22 | **12.162** | 21.198 | 0.7043 | 2.755 | — / 12.16 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 30.08 | **11.623** | 19.700 | 0.5723 | -4.453 | — / 11.62 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 21.71 | **11.192** | 12.338 | -1.9915 | 11.192 | — / 11.19 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 24.78 | **10.079** | 40.784 | 0.0227 | 0.233 | — / 10.08 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.94 | **9.952** | 13.789 | 0.7979 | 7.388 | — / 9.95 |

## [v2] `lag_gbdt` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.696** | Mean Station MAE: **6.353** | Median Station RMSE: **7.457**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.56 | **2.908** | 3.989 | 0.8045 | 1.116 | 2.91 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.55 | **3.372** | 4.536 | 0.6527 | 1.911 | 3.37 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.49 | **3.682** | 5.284 | 0.6407 | 1.481 | 3.68 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 16.91 | **3.789** | 5.478 | 0.5751 | -0.664 | 3.79 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.22 | **3.824** | 5.680 | 0.6034 | 0.762 | 3.82 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.34 | **3.997** | 5.928 | 0.5807 | 1.764 | 4.00 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 23.09 | **4.002** | 5.501 | 0.7316 | 1.583 | 4.00 / — |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 22.12 | 22.88 | **4.029** | 5.520 | 0.7617 | 0.762 | 4.03 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 25.28 | **4.086** | 5.768 | 0.6865 | 2.569 | 4.09 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 25.69 | **4.086** | 5.705 | 0.7047 | 2.121 | 4.09 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 25.78 | **4.112** | 5.431 | 0.7946 | 1.662 | 4.11 / — |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 490 | 24.60 | 25.99 | **4.128** | 5.771 | 0.7570 | 1.390 | 4.13 / — |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 454 | 24.15 | 25.61 | **4.185** | 5.937 | 0.7188 | 1.459 | 4.18 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 22.13 | **4.193** | 5.221 | 0.7193 | 2.544 | 4.19 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 25.13 | **4.205** | 5.729 | 0.7760 | 1.448 | 4.21 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.54 | **28.043** | 52.222 | 0.6610 | -18.699 | 28.04 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 47.06 | **21.682** | 43.966 | 0.6172 | -4.757 | 21.68 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 38.62 | **17.724** | 33.440 | 0.6553 | -7.654 | 17.72 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 43.64 | **16.292** | 29.712 | 0.7203 | -7.587 | 16.29 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.43 | **14.968** | 23.637 | 0.7225 | -5.638 | 14.97 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.79 | **13.931** | 24.252 | 0.4784 | 11.002 | 13.93 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 32.23 | **13.148** | 17.810 | 0.3479 | 9.600 | 13.15 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 42.96 | **12.864** | 14.973 | -1.5993 | 12.796 | 12.86 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 42.11 | **12.454** | 18.985 | 0.7646 | 4.369 | 12.45 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 21.13 | **10.620** | 12.011 | -2.0968 | 10.620 | 10.62 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 31.28 | **10.548** | 17.143 | 0.6775 | -3.464 | 10.55 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.42 | **10.381** | 18.281 | 0.7538 | 0.700 | 10.38 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 27.71 | **9.497** | 11.536 | 0.1764 | 8.393 | 9.50 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 42.95 | **9.476** | 12.508 | 0.7835 | 6.493 | 9.48 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 38.61 | **9.307** | 10.711 | -0.5960 | 8.790 | 9.31 / — |

## [v2] `lag_gbdt` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.700** | Mean Station MAE: **6.424** | Median Station RMSE: **7.470**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.79 | **3.029** | 4.129 | 0.7881 | 1.358 | 2.91 / 3.15 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.37 | **3.316** | 4.449 | 0.6396 | 1.869 | 3.37 / 3.26 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.05 | **3.793** | 5.485 | 0.5703 | -0.587 | 3.79 / 3.80 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.77 | **3.804** | 5.478 | 0.6241 | 0.399 | 3.82 / 3.78 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.87 | **3.927** | 5.321 | 0.6338 | 1.921 | 3.68 / 4.18 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.43 | **3.955** | 5.720 | 0.5943 | 1.919 | 4.00 / 3.91 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 22.88 | **3.993** | 5.426 | 0.7392 | 1.383 | 4.00 / 3.98 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.71 | **4.031** | 5.072 | 0.7350 | 2.122 | 4.19 / 3.87 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 22.99 | **4.049** | 5.572 | 0.7599 | 0.770 | 4.03 / 4.07 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 24.91 | **4.089** | 5.671 | 0.7002 | 2.443 | 4.09 / 4.09 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.74 | **4.095** | 5.335 | 0.8021 | 1.609 | 4.11 / 4.08 |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 977 | 24.77 | 25.96 | **4.150** | 5.828 | 0.7515 | 1.185 | 4.13 / 4.17 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 20.13 | **4.176** | 5.634 | 0.6392 | 2.808 | 4.32 / 4.03 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 25.05 | **4.209** | 5.713 | 0.7782 | 1.346 | 4.21 / 4.21 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 901 | 24.13 | 25.55 | **4.218** | 5.950 | 0.7157 | 1.424 | 4.18 / 4.25 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.06 | **29.426** | 54.882 | 0.6251 | -20.282 | 28.04 / 30.81 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 46.03 | **21.992** | 45.540 | 0.5882 | -5.465 | 21.68 / 22.31 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 38.87 | **18.263** | 34.064 | 0.6473 | -8.203 | 17.72 / 18.81 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 43.92 | **16.135** | 29.264 | 0.7286 | -7.256 | 16.29 / 15.98 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.30 | **15.106** | 24.207 | 0.7112 | -6.286 | 14.97 / 15.25 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.25 | **13.357** | 23.792 | 0.5020 | 10.188 | 13.93 / 12.77 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 42.95 | **13.019** | 15.127 | -1.6310 | 12.974 | 12.86 / 13.18 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 31.71 | **12.788** | 17.251 | 0.3907 | 9.048 | 13.15 / 12.42 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.25 | **12.215** | 19.014 | 0.7630 | 3.645 | 12.45 / 11.97 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 27.98 | **10.561** | 19.294 | 0.7366 | -0.281 | 10.38 / 10.74 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 31.01 | **10.509** | 17.097 | 0.6786 | -3.631 | 10.55 / 10.47 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 20.80 | **10.286** | 11.679 | -1.8051 | 10.286 | 10.62 / 9.92 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 38.83 | **9.745** | 10.836 | -0.5899 | 9.198 | 9.31 / 10.22 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 27.79 | **9.632** | 11.611 | 0.1660 | 8.519 | 9.50 / 9.77 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.48 | **9.480** | 12.480 | 0.7828 | 6.046 | 9.48 / 9.48 |

## [v2] `lag_gbdt` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.676** | Mean Station MAE: **6.444** | Median Station RMSE: **7.447**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.03 | **3.154** | 4.268 | 0.7709 | 1.606 | — / 3.15 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.18 | **3.258** | 4.359 | 0.6236 | 1.825 | — / 3.26 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 24.30 | **3.784** | 5.263 | 0.6461 | 0.026 | — / 3.78 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.20 | **3.796** | 5.493 | 0.5651 | -0.507 | — / 3.80 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 21.28 | **3.865** | 4.915 | 0.7511 | 1.691 | — / 3.87 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.53 | **3.912** | 5.493 | 0.6098 | 2.081 | — / 3.91 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.68 | **3.984** | 5.348 | 0.7468 | 1.181 | — / 3.98 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 19.75 | **4.031** | 5.328 | 0.6636 | 2.510 | — / 4.03 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 488 | 22.32 | 23.10 | **4.070** | 5.624 | 0.7580 | 0.778 | — / 4.07 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.70 | **4.078** | 5.233 | 0.8098 | 1.555 | — / 4.08 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 24.53 | **4.092** | 5.570 | 0.7136 | 2.314 | — / 4.09 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 26.12 | **4.144** | 5.737 | 0.8067 | -0.240 | — / 4.14 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.93 | **4.160** | 5.747 | 0.6943 | 2.453 | — / 4.16 |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 487 | 24.95 | 25.93 | **4.173** | 5.884 | 0.7457 | 0.979 | — / 4.17 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 20.26 | **4.176** | 5.358 | 0.6268 | 2.367 | — / 4.18 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 55.59 | **30.810** | 57.419 | 0.5892 | -21.866 | — / 30.81 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 44.97 | **22.308** | 47.093 | 0.5585 | -6.189 | — / 22.31 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 39.12 | **18.812** | 34.688 | 0.6392 | -8.762 | — / 18.81 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 44.21 | **15.976** | 28.807 | 0.7370 | -6.923 | — / 15.98 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 45.16 | **15.249** | 24.788 | 0.6995 | -6.960 | — / 15.25 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 42.95 | **13.176** | 15.281 | -1.6645 | 13.154 | — / 13.18 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 31.69 | **12.771** | 23.314 | 0.5257 | 9.356 | — / 12.77 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 31.17 | **12.418** | 16.657 | 0.4344 | 8.481 | — / 12.42 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.38 | **11.972** | 19.044 | 0.7613 | 2.910 | — / 11.97 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 27.53 | **10.745** | 20.278 | 0.7202 | -1.284 | — / 10.74 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 30.73 | **10.471** | 17.052 | 0.6796 | -3.797 | — / 10.47 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 39.07 | **10.221** | 10.970 | -0.5852 | 9.642 | — / 10.22 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 20.44 | **9.916** | 11.301 | -1.5095 | 9.916 | — / 9.92 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 27.87 | **9.770** | 11.687 | 0.1554 | 8.647 | — / 9.77 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 35.70 | **9.551** | 13.543 | 0.6994 | 5.840 | — / 9.55 |

## [v2] `ssm_gru_vsn` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.383** | Mean Station MAE: **6.160** | Median Station RMSE: **6.973**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 16.42 | **3.655** | 4.566 | 0.0729 | 1.974 | 3.65 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 15.55 | **3.770** | 5.148 | 0.5525 | -0.089 | 3.77 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.10 | **3.772** | 4.690 | 0.4848 | 1.525 | 3.77 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.80 | **3.773** | 5.199 | 0.6679 | 1.358 | 3.77 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.59 | **3.873** | 5.386 | 0.6539 | 1.013 | 3.87 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 13.85 | **3.893** | 4.691 | -0.1432 | 2.733 | 3.89 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.86 | **3.988** | 5.602 | 0.5334 | 1.676 | 3.99 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.92 | **4.026** | 5.423 | 0.6215 | -0.088 | 4.03 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.80 | **4.037** | 5.356 | 0.7644 | -0.541 | 4.04 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.59 | **4.118** | 5.458 | 0.6765 | 1.348 | 4.12 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.03 | **4.125** | 5.214 | 0.5599 | 2.053 | 4.12 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.81 | **4.132** | 5.210 | 0.7117 | 1.600 | 4.13 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 14.03 | **4.218** | 5.123 | -0.2510 | 3.012 | 4.22 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 24.31 | **4.235** | 5.639 | 0.6874 | 1.625 | 4.24 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.43 | **4.238** | 5.585 | 0.6593 | 1.021 | 4.24 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 55.98 | **30.158** | 53.174 | 0.6485 | -21.261 | 30.16 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 47.89 | **19.558** | 41.581 | 0.6576 | -3.922 | 19.56 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 37.43 | **17.374** | 33.476 | 0.6545 | -8.841 | 17.37 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.77 | **15.153** | 24.981 | 0.6900 | -7.297 | 15.15 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 46.78 | **14.258** | 23.847 | 0.8198 | -4.450 | 14.26 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.39 | **13.412** | 24.172 | 0.4819 | 10.605 | 13.41 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 40.30 | **12.048** | 19.974 | 0.7395 | 2.556 | 12.05 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.10 | **11.613** | 19.087 | 0.6003 | -6.647 | 11.61 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.25 | **10.921** | 12.950 | -0.0378 | 9.936 | 10.92 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.59 | **10.400** | 14.962 | 0.5398 | 4.952 | 10.40 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 41.98 | **10.295** | 13.333 | 0.7540 | 5.516 | 10.29 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.47 | **9.782** | 16.539 | 0.7985 | 0.755 | 9.78 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 20.34 | **9.492** | 10.255 | -4.3314 | 9.130 | 9.49 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.91 | **9.165** | 14.572 | 0.6415 | 6.606 | 9.16 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 37.73 | **9.073** | 11.232 | -0.4626 | 7.570 | 9.07 / — |

## [v2] `ssm_gru_vsn` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.373** | Mean Station MAE: **6.259** | Median Station RMSE: **7.088**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.45 | **3.506** | 4.810 | 0.7125 | 1.012 | 3.77 / 3.23 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.38 | **3.656** | 4.937 | 0.5563 | -0.118 | 3.77 / 3.54 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.91 | **3.787** | 5.182 | 0.6670 | 1.393 | 3.87 / 3.70 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.95 | **3.805** | 4.770 | -0.0323 | 2.496 | 3.65 / 3.96 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 16.37 | **3.859** | 4.756 | 0.4693 | 1.851 | 3.77 / 3.95 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.40 | **4.001** | 5.240 | 0.6879 | 1.074 | 4.24 / 3.76 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.99 | **4.031** | 5.123 | 0.7237 | 1.810 | 4.13 / 3.93 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.98 | **4.048** | 5.559 | 0.6130 | -0.385 | 4.25 / 3.85 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.47 | **4.088** | 5.388 | 0.7625 | -0.884 | 4.04 / 4.14 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.50 | **4.111** | 5.422 | 0.6197 | 0.547 | 4.03 / 4.20 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.52 | **4.137** | 5.615 | 0.7857 | -0.182 | 4.26 / 4.01 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.89 | **4.152** | 5.483 | 0.6736 | 1.680 | 4.12 / 4.19 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.37 | **4.219** | 5.935 | 0.4969 | -1.263 | 4.28 / 4.15 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.28 | **4.243** | 5.299 | 0.5350 | 2.308 | 4.12 / 4.36 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.58 | **4.271** | 5.795 | 0.4999 | 2.442 | 3.99 / 4.57 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.34 | **30.844** | 54.574 | 0.6293 | -21.012 | 30.16 / 31.53 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 49.28 | **20.417** | 41.703 | 0.6547 | -2.210 | 19.56 / 21.29 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 38.42 | **17.340** | 33.186 | 0.6652 | -8.650 | 17.37 / 17.31 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.35 | **14.978** | 24.650 | 0.7005 | -8.232 | 15.15 / 14.80 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 45.66 | **14.472** | 25.364 | 0.7961 | -5.518 | 14.26 / 14.69 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.30 | **13.908** | 25.842 | 0.4125 | 11.234 | 13.41 / 14.41 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 39.47 | **12.057** | 20.425 | 0.7265 | 1.861 | 12.05 / 12.07 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.09 | **11.680** | 13.892 | -0.1937 | 10.821 | 10.92 / 12.45 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.15 | **11.654** | 18.928 | 0.6060 | -5.484 | 11.61 / 11.70 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.90 | **10.824** | 15.263 | 0.5231 | 5.245 | 10.40 / 11.26 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.63 | **10.810** | 13.698 | -1.1575 | 9.651 | 9.07 / 12.57 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.77 | **10.465** | 13.682 | 0.7389 | 5.335 | 10.29 / 10.64 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 28.24 | **10.457** | 18.603 | 0.7551 | -0.017 | 9.78 / 11.15 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 909 | 23.46 | 25.11 | **9.405** | 35.644 | 0.0340 | 1.649 | 8.21 / 10.65 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 32.27 | **9.264** | 15.210 | 0.4852 | 2.844 | 8.26 / 10.28 |

## [v2] `ssm_gru_vsn` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.315** | Mean Station MAE: **6.345** | Median Station RMSE: **7.087**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.09 | **3.233** | 4.377 | 0.7591 | 0.659 | — / 3.23 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 15.21 | **3.539** | 4.709 | 0.5606 | -0.149 | — / 3.54 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.25 | **3.697** | 4.958 | 0.6820 | 1.791 | — / 3.70 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.36 | **3.762** | 4.867 | 0.7193 | 1.127 | — / 3.76 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 24.18 | **3.846** | 5.383 | 0.6298 | -0.085 | — / 3.85 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.17 | **3.927** | 5.032 | 0.7357 | 2.023 | — / 3.93 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 16.64 | **3.949** | 4.821 | 0.4532 | 2.185 | — / 3.95 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.48 | **3.955** | 4.965 | -0.1420 | 3.019 | — / 3.96 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.95 | **4.003** | 5.297 | 0.7437 | 1.261 | — / 4.00 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 23.95 | **4.010** | 5.427 | 0.8007 | 0.222 | — / 4.01 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.67 | **4.108** | 5.327 | 0.7380 | 1.456 | — / 4.11 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.54 | **4.113** | 5.464 | 0.7237 | 2.063 | — / 4.11 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.15 | **4.140** | 5.419 | 0.7606 | -1.230 | — / 4.14 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 21.73 | **4.145** | 5.425 | 0.7395 | 0.237 | — / 4.14 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.52 | **4.150** | 5.889 | 0.5002 | -1.181 | — / 4.15 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.70 | **31.530** | 55.938 | 0.6101 | -20.762 | — / 31.53 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 50.70 | **21.294** | 41.827 | 0.6517 | -0.462 | — / 21.29 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 39.43 | **17.306** | 32.887 | 0.6757 | -8.456 | — / 17.31 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.92 | **14.796** | 24.300 | 0.7112 | -9.205 | — / 14.80 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 44.54 | **14.688** | 26.805 | 0.7723 | -6.592 | — / 14.69 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 34.22 | **14.415** | 27.445 | 0.3427 | 11.877 | — / 14.41 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 41.55 | **12.568** | 15.808 | -1.8515 | 11.759 | — / 12.57 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.94 | **12.450** | 14.786 | -0.3518 | 11.718 | — / 12.45 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 38.62 | **12.066** | 20.873 | 0.7133 | 1.155 | — / 12.07 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 30.20 | **11.695** | 18.770 | 0.6117 | -4.332 | — / 11.70 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.23 | **11.261** | 15.566 | 0.5061 | 5.545 | — / 11.26 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 28.01 | **11.147** | 20.500 | 0.7140 | -0.807 | — / 11.15 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 25.62 | **10.646** | 40.986 | 0.0130 | 1.073 | — / 10.65 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 41.56 | **10.639** | 14.029 | 0.7232 | 5.151 | — / 10.64 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 34.14 | **10.276** | 17.064 | 0.3537 | 4.824 | — / 10.28 |

## [v2] `st_sat_gnn` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.386** | Mean Station MAE: **6.188** | Median Station RMSE: **7.122**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.67 | **2.711** | 3.526 | 0.4471 | 1.225 | 2.71 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 13.46 | **3.476** | 4.367 | 0.0093 | 2.344 | 3.48 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 15.85 | **3.608** | 4.907 | 0.5935 | 0.212 | 3.61 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 13.11 | **3.635** | 4.701 | -0.0534 | 2.095 | 3.63 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.33 | **3.781** | 4.881 | 0.7073 | 1.887 | 3.78 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 15.23 | **4.023** | 5.786 | 0.0576 | -0.004 | 4.02 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.30 | **4.175** | 5.465 | 0.7548 | -0.034 | 4.17 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.00 | **4.284** | 5.444 | 0.6853 | 1.785 | 4.28 / — |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 481 | 11.65 | 14.76 | **4.313** | 5.612 | -0.3570 | 3.104 | 4.31 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.60 | **4.332** | 5.644 | 0.6520 | 1.192 | 4.33 / — |
| `OPENAQ_354124` | Hua Hin Weather Station Prachuap Khiri Khan Meteorological Station | ภาคกลางและตะวันตก | 472 | 14.69 | 17.77 | **4.352** | 5.739 | 0.4912 | 3.088 | 4.35 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.61 | **4.365** | 6.234 | 0.4221 | 1.432 | 4.37 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 24.73 | **4.369** | 6.052 | 0.7889 | -1.854 | 4.37 / — |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 430 | 19.09 | 21.90 | **4.383** | 6.049 | 0.7988 | 2.808 | 4.38 / — |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 490 | 20.25 | 21.92 | **4.404** | 5.617 | 0.7371 | 1.669 | 4.40 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 55.74 | **28.604** | 53.328 | 0.6465 | -21.497 | 28.60 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 40.19 | **18.052** | 32.251 | 0.6794 | -6.080 | 18.05 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 36.91 | **16.557** | 33.217 | 0.0215 | 15.124 | 16.56 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 49.23 | **15.968** | 35.701 | 0.7476 | -2.583 | 15.97 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.41 | **13.465** | 21.879 | 0.7622 | -5.659 | 13.46 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.66 | **12.232** | 14.473 | -0.2963 | 11.344 | 12.23 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 42.83 | **12.005** | 20.505 | 0.7254 | 5.085 | 12.01 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 49.29 | **11.765** | 19.202 | 0.8832 | -1.943 | 11.77 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.56 | **11.254** | 18.511 | 0.6240 | -6.188 | 11.25 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.69 | **10.770** | 15.611 | 0.4990 | 5.054 | 10.77 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 44.14 | **10.322** | 14.517 | 0.7084 | 7.678 | 10.32 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 20.53 | **10.088** | 10.915 | -1.5571 | 10.024 | 10.09 / — |
| `OPENAQ_270250` | Phetbura garden | ภาคกลางและตะวันตก | 487 | 21.63 | 30.70 | **9.796** | 13.531 | 0.1216 | 9.073 | 9.80 / — |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 469 | 22.74 | 29.71 | **9.245** | 17.312 | 0.2741 | 6.971 | 9.24 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.52 | **9.215** | 15.943 | 0.8127 | 0.806 | 9.21 / — |

## [v2] `st_sat_gnn` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.543** | Mean Station MAE: **6.301** | Median Station RMSE: **7.132**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.19 | **2.920** | 3.653 | 0.3946 | 1.734 | 2.71 / 3.13 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.95 | **3.557** | 4.838 | 0.5740 | 0.450 | 3.61 / 3.50 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.15 | **3.669** | 4.727 | 0.7223 | 1.715 | 3.78 / 3.56 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.28 | **4.084** | 5.323 | 0.7682 | -0.074 | 4.17 / 3.99 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 24.75 | **4.214** | 5.899 | 0.7976 | -1.724 | 4.37 / 4.06 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.46 | **4.217** | 5.409 | 0.6675 | 1.143 | 4.33 / 4.10 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.65 | **4.325** | 6.136 | 0.4622 | -0.988 | 4.55 / 4.09 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.81 | **4.333** | 5.908 | 0.5627 | -0.559 | 4.51 / 4.15 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.31 | **4.342** | 5.447 | 0.6875 | 2.124 | 4.28 / 4.40 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 951 | 11.77 | 14.79 | **4.342** | 5.708 | -0.4258 | 3.022 | 4.31 / 4.37 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 16.41 | **4.383** | 5.964 | 0.0014 | 1.155 | 4.02 / 4.76 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 21.00 | **4.413** | 5.908 | 0.8068 | 1.892 | 4.38 / 4.44 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.42 | **4.417** | 5.863 | 0.6460 | 1.839 | 4.56 / 4.27 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.21 | **4.422** | 5.820 | 0.5618 | 0.262 | 4.47 / 4.37 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.40 | **4.449** | 5.822 | 0.6840 | 0.936 | 4.41 / 4.49 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.73 | **29.178** | 53.705 | 0.6411 | -21.613 | 28.60 / 29.75 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 41.55 | **18.342** | 31.987 | 0.6890 | -5.526 | 18.05 / 18.64 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 50.44 | **16.848** | 35.948 | 0.7434 | -1.048 | 15.97 / 17.75 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 36.25 | **15.740** | 31.568 | 0.1234 | 14.188 | 16.56 / 14.91 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.96 | **13.154** | 21.085 | 0.7809 | -5.626 | 13.46 / 12.83 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.97 | **12.507** | 14.762 | -0.3480 | 11.700 | 12.23 / 12.79 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.87 | **11.991** | 20.810 | 0.7161 | 5.263 | 12.01 / 11.98 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 48.85 | **11.832** | 19.850 | 0.8751 | -2.334 | 11.77 / 11.90 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.82 | **11.298** | 18.819 | 0.6105 | -5.822 | 11.25 / 11.34 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.61 | **10.987** | 15.630 | 0.4999 | 5.946 | 10.77 / 11.21 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 44.13 | **10.931** | 15.477 | 0.6659 | 7.700 | 10.32 / 11.55 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.64 | **10.294** | 12.797 | -0.5060 | -9.644 | 11.20 / 9.38 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 20.70 | **10.218** | 11.009 | -1.4923 | 10.185 | 10.09 / 10.36 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 27.79 | **9.418** | 17.243 | 0.7896 | -0.468 | 9.21 / 9.63 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 36.11 | **9.296** | 15.063 | 0.6225 | 6.528 | 8.97 / 9.64 |

## [v2] `st_sat_gnn` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.640** | Mean Station MAE: **6.415** | Median Station RMSE: **7.228**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 16.71 | **3.129** | 3.775 | 0.3399 | 2.242 | — / 3.13 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.05 | **3.505** | 4.766 | 0.5500 | 0.695 | — / 3.50 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.97 | **3.555** | 4.563 | 0.7381 | 1.539 | — / 3.56 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.27 | **3.992** | 5.176 | 0.7817 | -0.114 | — / 3.99 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 24.77 | **4.056** | 5.739 | 0.8066 | -1.592 | — / 4.06 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.00 | **4.092** | 6.001 | 0.4811 | -0.699 | — / 4.09 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.33 | **4.101** | 5.161 | 0.6844 | 1.094 | — / 4.10 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.96 | **4.147** | 5.652 | 0.5919 | -0.306 | — / 4.15 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 21.02 | **4.266** | 5.769 | 0.6571 | 1.431 | — / 4.27 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 21.63 | **4.290** | 5.463 | 0.5712 | 2.743 | — / 4.29 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.77 | **4.321** | 5.535 | 0.7331 | -0.438 | — / 4.32 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.29 | **4.346** | 5.584 | 0.7890 | 0.561 | — / 4.35 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.14 | **4.352** | 5.337 | 0.8021 | 1.002 | — / 4.35 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 24.15 | **4.353** | 5.955 | 0.7133 | 0.049 | — / 4.35 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 470 | 11.89 | 14.83 | **4.372** | 5.804 | -0.5003 | 2.939 | — / 4.37 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 55.73 | **29.752** | 54.079 | 0.6356 | -21.729 | — / 29.75 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 42.92 | **18.638** | 31.716 | 0.6984 | -4.961 | — / 18.64 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 51.68 | **17.746** | 36.199 | 0.7391 | 0.519 | — / 17.75 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 35.57 | **14.906** | 29.788 | 0.2256 | 13.231 | — / 14.91 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.53 | **12.831** | 20.225 | 0.7999 | -5.591 | — / 12.83 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 31.29 | **12.787** | 15.049 | -0.4004 | 12.062 | — / 12.79 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 42.91 | **11.978** | 21.114 | 0.7066 | 5.444 | — / 11.98 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 48.40 | **11.899** | 20.483 | 0.8671 | -2.728 | — / 11.90 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 44.13 | **11.553** | 16.399 | 0.6218 | 7.723 | — / 11.55 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 29.07 | **11.342** | 19.120 | 0.5971 | -5.459 | — / 11.34 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.55 | **11.210** | 15.649 | 0.5008 | 6.862 | — / 11.21 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 20.88 | **10.363** | 11.113 | -1.4267 | 10.363 | — / 10.36 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 25.31 | **10.191** | 40.544 | 0.0342 | 0.759 | — / 10.19 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.34 | **10.037** | 14.437 | 0.7785 | 6.796 | — / 10.04 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 36.59 | **9.642** | 16.418 | 0.5582 | 6.723 | — / 9.64 |

## [v2] `vsn_tcn_patch` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.353** | Mean Station MAE: **6.130** | Median Station RMSE: **7.162**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 14.13 | **2.554** | 3.325 | 0.5084 | -0.318 | 2.55 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.69 | **3.250** | 4.446 | 0.7572 | 0.245 | 3.25 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 13.50 | **3.441** | 4.264 | 0.0555 | 2.384 | 3.44 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 15.50 | **3.491** | 4.841 | 0.6043 | -0.145 | 3.49 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.12 | **3.827** | 4.698 | 0.4832 | 1.538 | 3.83 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 16.53 | **3.881** | 4.976 | 0.5992 | 1.547 | 3.88 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.13 | **3.925** | 5.389 | 0.6534 | 1.560 | 3.92 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.94 | **3.969** | 5.373 | 0.6285 | -0.069 | 3.97 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.32 | **4.023** | 5.319 | 0.6926 | 1.084 | 4.02 / — |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 430 | 19.09 | 20.98 | **4.050** | 5.216 | 0.8504 | 1.889 | 4.05 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.54 | **4.051** | 5.785 | 0.5023 | 1.359 | 4.05 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 21.96 | **4.082** | 5.434 | 0.7575 | -1.375 | 4.08 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.17 | **4.114** | 5.504 | 0.6690 | 0.765 | 4.11 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 24.67 | **4.121** | 5.607 | 0.8188 | -1.908 | 4.12 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.43 | **4.179** | 5.515 | 0.7302 | -0.078 | 4.18 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 54.75 | **29.605** | 54.428 | 0.6317 | -22.485 | 29.61 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 47.88 | **17.006** | 38.123 | 0.7122 | -3.937 | 17.01 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 41.67 | **16.128** | 29.224 | 0.7367 | -4.602 | 16.13 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 43.92 | **15.379** | 27.734 | 0.7563 | -7.306 | 15.38 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 33.16 | **14.574** | 27.709 | 0.3192 | 11.374 | 14.57 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 44.47 | **12.479** | 18.935 | 0.8219 | -6.600 | 12.48 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 30.21 | **12.030** | 19.646 | 0.5765 | -4.538 | 12.03 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 44.16 | **11.989** | 17.313 | 0.5853 | 7.699 | 11.99 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.59 | **11.647** | 16.301 | 0.4537 | 5.959 | 11.65 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 39.63 | **11.188** | 18.682 | 0.7721 | 1.891 | 11.19 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 28.69 | **10.440** | 12.793 | -0.0129 | 9.376 | 10.44 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 36.91 | **9.803** | 15.957 | 0.5701 | 7.605 | 9.80 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.35 | **9.672** | 16.634 | 0.7962 | 0.629 | 9.67 / — |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 486 | 27.17 | 21.09 | **8.947** | 13.251 | 0.5090 | -6.080 | 8.95 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 29.94 | **8.894** | 12.441 | 0.0995 | -6.790 | 8.89 / — |

## [v2] `vsn_tcn_patch` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.470** | Mean Station MAE: **6.312** | Median Station RMSE: **7.222**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.15 | **3.360** | 4.484 | 0.7501 | 0.715 | 3.25 / 3.47 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.24 | **3.623** | 4.871 | 0.5681 | 0.738 | 3.49 / 3.76 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.11 | **3.787** | 5.093 | 0.6784 | 0.597 | 3.92 / 3.64 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.10 | **3.909** | 5.219 | 0.6477 | 0.151 | 3.97 / 3.85 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.56 | **3.969** | 5.254 | 0.7742 | -0.795 | 4.08 / 3.85 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 935 | 10.99 | 14.05 | **3.988** | 4.876 | -0.2643 | 3.064 | 3.44 / 4.55 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 20.37 | **4.024** | 5.239 | 0.8481 | 1.264 | 4.05 / 4.00 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.71 | **4.076** | 5.528 | 0.6172 | -0.661 | 4.30 / 3.85 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.02 | **4.089** | 5.123 | -0.1908 | 2.561 | 2.55 / 5.62 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.33 | **4.111** | 5.354 | 0.6742 | 1.004 | 4.11 / 4.11 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.43 | **4.158** | 5.560 | 0.7119 | 0.971 | 4.29 / 4.02 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.91 | **4.158** | 5.932 | 0.4975 | 0.278 | 4.22 / 4.09 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 24.19 | **4.180** | 5.820 | 0.8029 | -2.286 | 4.12 / 4.24 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.10 | **4.181** | 5.206 | 0.7146 | 1.917 | 4.20 / 4.17 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.12 | **4.186** | 5.778 | 0.5027 | 1.981 | 4.05 / 4.33 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.02 | **30.456** | 56.274 | 0.6059 | -22.327 | 29.61 / 31.31 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 47.36 | **19.789** | 42.786 | 0.6365 | -4.136 | 17.01 / 22.63 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 41.55 | **16.832** | 30.623 | 0.7149 | -5.525 | 16.13 / 17.55 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 45.67 | **15.940** | 27.787 | 0.7553 | -5.507 | 15.38 / 16.50 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.12 | **14.181** | 26.899 | 0.3635 | 11.057 | 14.57 / 13.78 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.84 | **13.264** | 20.423 | 0.7944 | -5.738 | 12.48 / 14.08 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.37 | **12.727** | 17.404 | 0.3799 | 7.710 | 11.65 / 13.84 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.66 | **12.311** | 19.679 | 0.7462 | 4.056 | 11.19 / 13.45 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 31.60 | **12.268** | 19.483 | 0.5826 | -3.039 | 12.03 / 12.50 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.65 | **11.360** | 15.875 | 0.6485 | 7.211 | 11.99 / 10.72 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.63 | **10.971** | 12.481 | -1.9514 | 9.890 | 9.25 / 12.78 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.83 | **10.388** | 17.194 | 0.5081 | 8.253 | 9.80 / 11.01 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 27.49 | **10.326** | 19.225 | 0.7384 | -0.769 | 9.67 / 10.99 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 27.71 | **9.681** | 11.920 | 0.1210 | 8.436 | 10.44 / 8.91 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 37.63 | **9.365** | 11.422 | -0.4999 | 7.657 | 7.28 / 11.48 |

## [v2] `vsn_tcn_patch` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.514** | Mean Station MAE: **6.455** | Median Station RMSE: **7.203**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.62 | **3.472** | 4.523 | 0.7427 | 1.197 | — / 3.47 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 23.04 | **3.642** | 4.761 | 0.7068 | -0.415 | — / 3.64 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.23 | **3.750** | 5.027 | 0.7661 | 0.748 | — / 3.75 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.00 | **3.759** | 4.902 | 0.5238 | 1.648 | — / 3.76 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.90 | **3.846** | 5.197 | 0.6549 | -0.372 | — / 3.85 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.27 | **3.848** | 5.059 | 0.6673 | 0.374 | — / 3.85 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.17 | **3.855** | 5.066 | 0.7908 | -0.212 | — / 3.85 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.55 | **3.973** | 5.214 | 0.7516 | 0.862 | — / 3.97 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 19.74 | **3.998** | 5.263 | 0.8457 | 0.628 | — / 4.00 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.97 | **4.023** | 5.347 | 0.7361 | 0.758 | — / 4.02 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.44 | **4.031** | 5.462 | 0.7385 | -0.375 | — / 4.03 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 18.50 | **4.089** | 5.759 | 0.5221 | 0.803 | — / 4.09 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.48 | **4.107** | 5.198 | 0.6798 | 1.247 | — / 4.11 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 21.00 | **4.159** | 5.438 | 0.6953 | 1.411 | — / 4.16 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.23 | **4.165** | 5.059 | 0.7327 | 2.076 | — / 4.17 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 55.29 | **31.308** | 58.061 | 0.5800 | -22.168 | — / 31.31 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 46.82 | **22.630** | 47.073 | 0.5588 | -4.340 | — / 22.63 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 41.42 | **17.550** | 31.985 | 0.6932 | -6.465 | — / 17.55 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 47.44 | **16.505** | 27.841 | 0.7544 | -3.695 | — / 16.50 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 47.28 | **14.080** | 21.865 | 0.7662 | -4.840 | — / 14.08 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 32.19 | **13.836** | 18.469 | 0.3047 | 9.509 | — / 13.84 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 33.07 | **13.780** | 26.047 | 0.4080 | 10.733 | — / 13.78 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 43.72 | **13.450** | 20.641 | 0.7196 | 6.251 | — / 13.45 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 32.98 | **12.504** | 19.320 | 0.5886 | -1.552 | — / 12.50 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 40.81 | **11.480** | 13.632 | -1.1203 | 11.014 | — / 11.48 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 38.80 | **11.005** | 18.409 | 0.4445 | 8.937 | — / 11.01 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 26.61 | **10.994** | 21.555 | 0.6838 | -2.200 | — / 10.99 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 43.12 | **10.718** | 14.256 | 0.7142 | 6.711 | — / 10.72 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 21.93 | **10.622** | 11.164 | -5.2213 | 10.453 | — / 10.62 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 33.16 | **9.860** | 15.600 | 0.4598 | 3.847 | — / 9.86 |
