# รายงานผลการประเมินรายสถานี (PM25) — Per-Station Breakdown

> Generated: `2026-12-06T08:50:49.213016+00:00`
> Full Per-Station CSV (ทุกสถานี): [`station_metrics_pm25.csv`](station_metrics_pm25.csv)
> Top-15 Ranking Filter: stations with `N >= 30` samples (all stations remain in CSV).

## [v1] `itransformer` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.412** | Mean Station MAE: **7.380** | Median Station RMSE: **8.506**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.59 | **4.544** | 6.352 | 0.4520 | 2.492 | 4.54 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 16.59 | **4.605** | 6.438 | 0.4130 | -0.985 | 4.61 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.90 | **4.647** | 6.325 | 0.5085 | 2.457 | 4.65 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.07 | **4.691** | 6.682 | 0.3360 | 1.888 | 4.69 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 19.30 | **4.695** | 6.660 | 0.5154 | 1.897 | 4.70 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.58 | **4.711** | 6.394 | 0.4737 | 0.573 | 4.71 / — |
| `OPENAQ_270250` | Phetbura garden | ภาคกลางและตะวันตก | 487 | 21.63 | 24.12 | **4.810** | 6.532 | 0.7953 | 2.492 | 4.81 / — |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 430 | 19.09 | 20.07 | **4.888** | 6.605 | 0.7601 | 0.976 | 4.89 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.70 | **4.921** | 6.688 | 0.4003 | 2.955 | 4.92 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.87 | **4.942** | 6.699 | 0.4644 | 2.295 | 4.94 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 19.13 | **4.949** | 6.325 | 0.3246 | 3.487 | 4.95 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 23.34 | **4.971** | 7.023 | 0.5591 | 2.490 | 4.97 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.60 | **5.031** | 6.766 | 0.5139 | 2.386 | 5.03 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 27.22 | **5.033** | 7.291 | 0.3466 | 2.759 | 5.03 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.61 | **5.074** | 6.793 | 0.7341 | 0.028 | 5.07 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 64.43 | **34.347** | 55.600 | 0.6157 | -12.804 | 34.35 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 40.75 | **20.776** | 37.863 | 0.5580 | -5.525 | 20.78 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 47.40 | **20.451** | 41.623 | 0.6569 | -4.414 | 20.45 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 49.64 | **18.642** | 28.861 | 0.4560 | 11.900 | 18.64 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.12 | **16.782** | 32.433 | 0.6667 | -11.105 | 16.78 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 47.61 | **16.596** | 26.051 | 0.6629 | -3.453 | 16.60 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 43.18 | **15.825** | 26.207 | -0.1597 | 13.875 | 15.82 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.61 | **15.538** | 28.447 | 0.2824 | 10.824 | 15.54 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.54 | **13.195** | 18.473 | 0.2985 | 6.906 | 13.20 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 44.66 | **13.095** | 19.630 | 0.4668 | 8.195 | 13.10 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.93 | **13.016** | 21.257 | 0.5042 | -6.819 | 13.02 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 22.43 | **11.325** | 12.151 | -6.4840 | 11.216 | 11.32 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 40.52 | **11.151** | 12.737 | -0.8808 | 10.356 | 11.15 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 25.71 | **10.977** | 20.028 | 0.7045 | -2.006 | 10.98 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 39.93 | **10.943** | 13.831 | -1.6612 | 10.117 | 10.94 / — |

## [v1] `itransformer` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.392** | Mean Station MAE: **7.371** | Median Station RMSE: **8.470**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.63 | **4.499** | 6.063 | 0.5431 | 2.199 | 4.65 / 4.35 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.80 | **4.500** | 6.323 | 0.4289 | -0.839 | 4.61 / 4.39 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.50 | **4.504** | 6.306 | 0.4077 | 1.361 | 4.69 / 4.31 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.83 | **4.508** | 6.147 | 0.4669 | 2.612 | 4.54 / 4.46 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.84 | **4.529** | 6.239 | 0.5576 | 1.519 | 4.70 / 4.36 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.37 | **4.599** | 6.203 | 0.5022 | 0.422 | 4.71 / 4.49 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 18.67 | **4.706** | 6.091 | 0.3247 | 3.167 | 4.95 / 4.46 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.81 | **4.735** | 6.372 | 0.4964 | 2.297 | 4.94 / 4.52 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.30 | **4.803** | 6.477 | 0.4389 | 2.677 | 4.92 / 4.68 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.48 | **4.890** | 6.530 | 0.5510 | 2.300 | 5.03 / 4.75 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.95 | **4.916** | 6.377 | 0.6673 | -1.410 | 5.09 / 4.74 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 26.86 | **4.964** | 7.038 | 0.3797 | 2.489 | 5.03 / 4.89 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 902 | 20.65 | 22.25 | **4.966** | 6.540 | 0.6448 | 1.604 | 5.12 / 4.80 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.36 | **5.005** | 6.823 | 0.5755 | 0.705 | 5.09 / 4.92 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 20.41 | **5.008** | 6.680 | 0.7530 | 1.306 | 4.89 / 5.13 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 62.02 | **34.880** | 58.287 | 0.5772 | -15.332 | 34.35 / 35.41 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.37 | **21.688** | 40.572 | 0.4996 | -9.704 | 20.78 / 22.62 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 43.45 | **21.044** | 44.287 | 0.6106 | -8.047 | 20.45 / 21.65 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.10 | **17.128** | 27.933 | 0.6154 | -5.482 | 16.60 / 17.68 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.83 | **17.112** | 33.067 | 0.6535 | -11.348 | 16.78 / 17.44 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.09 | **17.062** | 26.869 | 0.5268 | 7.487 | 18.64 / 15.46 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 42.14 | **16.603** | 17.763 | -4.9784 | 16.400 | 16.81 / 16.38 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.10 | **15.012** | 27.636 | 0.3281 | 10.040 | 15.54 / 14.47 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.68 | **13.335** | 18.451 | 0.3030 | 7.016 | 13.20 / 13.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.61 | **12.980** | 21.524 | 0.4906 | -7.029 | 13.02 / 12.94 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.11 | **12.821** | 21.430 | 0.2359 | 8.534 | 15.82 / 9.65 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.35 | **12.263** | 17.966 | 0.5498 | 6.919 | 13.10 / 11.41 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.52 | **11.690** | 22.799 | 0.6322 | -3.744 | 10.98 / 12.42 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 575 | 34.55 | 42.38 | **11.069** | 16.953 | 0.6660 | 7.828 | 10.93 / 11.52 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.70 | **10.937** | 13.539 | -1.4821 | 10.069 | 10.94 / 10.93 |

## [v1] `itransformer` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.318** | Mean Station MAE: **7.290** | Median Station RMSE: **8.369**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 18.90 | **4.306** | 5.883 | 0.4837 | 0.804 | — / 4.31 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.36 | **4.348** | 5.783 | 0.5793 | 1.936 | — / 4.35 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.37 | **4.362** | 5.782 | 0.6038 | 1.136 | — / 4.36 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.02 | **4.391** | 6.201 | 0.4457 | -0.686 | — / 4.39 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 18.19 | **4.456** | 5.839 | 0.3243 | 2.836 | — / 4.46 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 19.10 | **4.465** | 5.900 | 0.4855 | 2.753 | — / 4.46 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.16 | **4.485** | 6.003 | 0.5314 | 0.269 | — / 4.49 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.75 | **4.519** | 6.010 | 0.5328 | 2.299 | — / 4.52 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.88 | **4.684** | 6.256 | 0.4777 | 2.396 | — / 4.68 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.28 | **4.743** | 6.285 | 0.6780 | -1.095 | — / 4.74 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.36 | **4.745** | 6.280 | 0.5882 | 2.212 | — / 4.75 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.84 | **4.763** | 6.336 | 0.6502 | 0.642 | — / 4.76 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 21.75 | **4.804** | 6.457 | 0.6502 | 1.148 | — / 4.80 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 24.24 | **4.839** | 6.306 | 0.6516 | 0.429 | — / 4.84 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.95 | **4.882** | 6.355 | 0.6425 | 1.451 | — / 4.88 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 59.60 | **35.413** | 60.857 | 0.5386 | -17.860 | — / 35.41 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 33.92 | **22.617** | 43.157 | 0.4415 | -13.961 | — / 22.62 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.41 | **21.651** | 46.850 | 0.5630 | -11.757 | — / 21.65 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.52 | **17.682** | 29.767 | 0.5666 | -7.596 | — / 17.68 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 39.54 | **17.444** | 33.693 | 0.6403 | -11.593 | — / 17.44 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.48 | **15.460** | 24.685 | 0.5990 | 3.014 | — / 15.46 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 31.58 | **14.475** | 26.782 | 0.3740 | 9.240 | — / 14.47 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.81 | **13.479** | 18.429 | 0.3077 | 7.128 | — / 13.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.29 | **12.944** | 21.785 | 0.4770 | -7.236 | — / 12.94 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.29 | **12.419** | 25.321 | 0.5637 | -5.521 | — / 12.42 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.75 | **11.521** | 17.259 | 0.6834 | 7.203 | — / 11.52 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 42.02 | **11.412** | 16.090 | 0.6359 | 5.616 | — / 11.41 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 25.34 | **11.219** | 12.897 | -6.7055 | 10.874 | — / 11.22 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 39.44 | **10.929** | 13.213 | -1.3000 | 10.016 | — / 10.93 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.14 | **10.637** | 12.877 | -0.0252 | 8.916 | — / 10.64 |

## [v1] `itransformer` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.056** | Mean Station MAE: **7.113** | Median Station RMSE: **8.068**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.64 | **3.984** | 5.518 | 0.5705 | 1.421 | 4.13 / 3.81 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.35 | **4.183** | 5.649 | 0.5872 | -0.595 | 4.15 / 4.22 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.55 | **4.193** | 5.621 | 0.6073 | 2.113 | 4.23 / 4.15 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.85 | **4.241** | 6.128 | 0.4406 | 1.715 | 4.32 / 4.16 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.58 | **4.251** | 5.989 | 0.5923 | 1.260 | 4.32 / 4.18 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.58 | **4.257** | 5.579 | 0.4335 | 2.077 | 4.33 / 4.18 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.53 | **4.270** | 5.874 | 0.6366 | 1.350 | 4.17 / 4.37 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.62 | **4.470** | 6.276 | 0.4376 | -1.017 | 4.52 / 4.42 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.65 | **4.492** | 6.399 | 0.4872 | 0.279 | 4.50 / 4.49 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.00 | **4.528** | 6.390 | 0.4539 | 2.378 | 4.46 / 4.59 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.54 | **4.528** | 5.937 | 0.3138 | 2.588 | 4.43 / 4.64 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.73 | **4.579** | 6.500 | 0.6146 | 1.072 | 4.47 / 4.69 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.51 | **4.606** | 6.470 | 0.6161 | 2.772 | 4.55 / 4.66 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 26.08 | **4.678** | 6.625 | 0.4558 | 2.562 | 4.55 / 4.81 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 18.00 | **4.686** | 5.905 | 0.4226 | 3.034 | 4.72 / 4.66 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.24 | **35.727** | 60.698 | 0.5415 | -20.104 | 35.46 / 35.99 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.00 | **22.702** | 41.880 | 0.4668 | -10.068 | 22.29 / 23.12 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.72 | **20.511** | 44.222 | 0.6117 | -9.773 | 20.64 / 20.38 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.42 | **18.540** | 30.922 | 0.5287 | -8.161 | 18.18 / 18.91 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.87 | **17.735** | 34.189 | 0.6296 | -10.315 | 18.02 / 17.45 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.57 | **17.420** | 27.834 | 0.4922 | 7.967 | 17.19 / 17.65 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.87 | **14.004** | 23.702 | 0.3822 | -7.766 | 14.13 / 13.88 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 39.36 | **13.657** | 15.266 | -3.4157 | 13.625 | 13.68 / 13.63 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.12 | **13.584** | 25.124 | 0.4447 | 9.065 | 13.63 / 13.54 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.64 | **13.549** | 18.320 | 0.3129 | 7.985 | 13.47 / 13.63 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 41.49 | **12.375** | 14.773 | -1.9551 | 11.858 | 12.00 / 12.79 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 23.23 | **11.949** | 12.784 | -7.2133 | 11.889 | 11.95 / 11.95 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.56 | **11.890** | 21.890 | 0.6609 | -2.695 | 11.62 / 12.17 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.35 | **11.335** | 16.230 | 0.6326 | 5.913 | 11.32 / 11.35 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.65 | **11.093** | 16.632 | 0.5398 | 8.071 | 11.01 / 11.18 |

## [v1] `itransformer` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.412** | Mean Station MAE: **7.202** | Median Station RMSE: **8.421**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 18.58 | **3.907** | 5.502 | 0.5499 | 0.402 | 3.91 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.82 | **4.125** | 5.693 | 0.5599 | 1.722 | 4.12 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.05 | **4.246** | 5.937 | 0.5463 | -0.955 | 4.25 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.23 | **4.309** | 5.879 | 0.6223 | 0.829 | 4.31 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 16.93 | **4.342** | 5.786 | 0.3623 | 2.121 | 4.34 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.30 | **4.416** | 5.890 | 0.4144 | 1.662 | 4.42 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.84 | **4.528** | 6.574 | 0.3880 | 0.267 | 4.53 / — |
| `OPENAQ_368391` | Suan Luang Rama IX | ภาคกลางและตะวันตก | 474 | 15.86 | 18.11 | **4.537** | 6.074 | 0.5850 | 2.246 | 4.54 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.08 | **4.594** | 6.286 | 0.5143 | 0.617 | 4.59 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.86 | **4.641** | 6.129 | 0.6011 | 1.646 | 4.64 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 20.07 | **4.662** | 6.649 | 0.5974 | 0.451 | 4.66 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.80 | **4.672** | 6.177 | 0.5313 | 2.358 | 4.67 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.48 | **4.673** | 6.405 | 0.7636 | -0.097 | 4.67 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.84 | **4.684** | 6.324 | 0.5655 | 1.598 | 4.68 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 25.06 | **4.735** | 6.480 | 0.6414 | -0.136 | 4.74 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 55.24 | **32.018** | 57.827 | 0.5843 | -21.997 | 32.02 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 28.43 | **23.429** | 46.163 | 0.3430 | -17.845 | 23.43 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 41.73 | **22.167** | 49.728 | 0.5103 | -10.086 | 22.17 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 39.27 | **21.559** | 39.034 | 0.5172 | -11.961 | 21.56 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.41 | **17.948** | 28.581 | 0.5943 | -7.656 | 17.95 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.47 | **14.786** | 24.299 | 0.6144 | 3.726 | 14.79 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.26 | **13.285** | 18.731 | 0.2787 | 5.622 | 13.29 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.05 | **12.795** | 21.369 | 0.4989 | -7.696 | 12.79 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 25.36 | **12.351** | 22.321 | 0.6329 | -2.357 | 12.35 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.80 | **11.664** | 16.117 | 0.6406 | 4.340 | 11.66 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 32.80 | **11.520** | 24.832 | 0.6625 | -4.781 | 11.52 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 22.43 | **11.438** | 12.754 | -7.2452 | 11.213 | 11.44 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 32.13 | **11.288** | 15.246 | 0.7206 | 2.274 | 11.29 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 27.22 | **11.253** | 20.471 | 0.6284 | 5.430 | 11.25 / — |
| `OPENAQ_3047300` | Sports Stadium, Chumphon Province | ภาคใต้ | 464 | 13.62 | 23.92 | **10.837** | 12.473 | -1.1864 | 10.306 | 10.84 / — |

## [v1] `itransformer` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.370** | Mean Station MAE: **7.268** | Median Station RMSE: **8.289**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 18.28 | **3.782** | 5.268 | 0.5867 | 0.144 | 3.91 / 3.65 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.82 | **3.951** | 5.406 | 0.5876 | 1.608 | 4.12 / 3.75 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 16.68 | **4.133** | 5.465 | 0.4186 | 1.725 | 4.34 / 3.90 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.61 | **4.211** | 5.680 | 0.4127 | 1.113 | 4.42 / 4.00 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.31 | **4.226** | 5.870 | 0.5543 | -0.635 | 4.25 / 4.21 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.66 | **4.297** | 5.864 | 0.6092 | 0.341 | 4.31 / 4.28 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.69 | **4.482** | 5.921 | 0.6308 | 1.507 | 4.64 / 4.32 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.89 | **4.501** | 6.166 | 0.4916 | 2.278 | 4.83 / 4.17 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.69 | **4.510** | 6.079 | 0.5988 | 1.482 | 4.68 / 4.33 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.14 | **4.568** | 6.293 | 0.5040 | 0.776 | 4.59 / 4.54 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.64 | **4.601** | 5.939 | 0.6159 | 1.639 | 4.78 / 4.42 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.70 | **4.637** | 6.722 | 0.3547 | -0.932 | 4.53 / 4.75 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.16 | **4.656** | 6.592 | 0.6037 | 0.498 | 4.66 / 4.65 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.66 | **4.685** | 6.304 | 0.5072 | 2.144 | 4.77 / 4.59 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 15.65 | **4.743** | 5.524 | -0.2601 | 3.360 | 4.75 / 4.71 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 53.82 | **35.546** | 63.200 | 0.5029 | -23.531 | 32.02 / 39.08 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 29.10 | **23.978** | 46.752 | 0.3356 | -17.969 | 23.43 / 24.54 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.88 | **22.944** | 51.070 | 0.4822 | -11.607 | 22.17 / 23.74 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.27 | **21.655** | 38.948 | 0.5193 | -10.912 | 21.56 / 21.75 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.02 | **18.200** | 28.860 | 0.5895 | -7.558 | 17.95 / 18.46 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.21 | **13.958** | 23.346 | 0.6427 | 2.600 | 14.79 / 13.12 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.86 | **13.208** | 18.613 | 0.2907 | 5.196 | 13.29 / 13.13 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.62 | **12.827** | 23.279 | 0.6165 | -2.638 | 12.35 / 13.31 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.91 | **12.755** | 21.729 | 0.4808 | -7.731 | 12.79 / 12.72 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 33.38 | **12.458** | 26.345 | 0.6240 | -4.246 | 11.52 / 13.40 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.28 | **12.410** | 22.052 | 0.5722 | 6.218 | 11.25 / 13.59 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.72 | **12.147** | 15.490 | -0.4842 | 10.453 | 10.45 / 13.87 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 31.91 | **11.808** | 15.935 | 0.6965 | 1.878 | 11.29 / 12.33 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 39.95 | **11.489** | 15.773 | 0.6530 | 3.516 | 11.66 / 11.31 |
| `OPENAQ_2328` | Natural Resources and Environment Office, Chiangrai | ภาคเหนือ | 950 | 28.09 | 28.61 | **11.466** | 21.148 | 0.6065 | 0.518 | 10.63 / 12.29 |

## [v1] `itransformer` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.227** | Mean Station MAE: **7.369** | Median Station RMSE: **8.237**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 17.96 | **3.650** | 5.008 | 0.6258 | -0.130 | — / 3.65 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.82 | **3.748** | 5.053 | 0.6225 | 1.475 | — / 3.75 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 16.40 | **3.899** | 5.083 | 0.4838 | 1.283 | — / 3.90 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 15.90 | **3.999** | 5.456 | 0.4101 | 0.546 | — / 4.00 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.35 | **4.168** | 5.602 | 0.5812 | 1.862 | — / 4.17 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.58 | **4.205** | 5.802 | 0.5624 | -0.310 | — / 4.21 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.09 | **4.284** | 5.847 | 0.5948 | -0.152 | — / 4.28 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.51 | **4.320** | 5.701 | 0.6606 | 1.365 | — / 4.32 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.54 | **4.335** | 5.823 | 0.6322 | 1.365 | — / 4.33 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 466 | 16.92 | 18.38 | **4.415** | 5.637 | 0.6546 | 1.460 | — / 4.42 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.40 | **4.532** | 6.072 | 0.6736 | 0.904 | — / 4.53 |
| `OPENAQ_368397` | Rama VIII Park | ภาคกลางและตะวันตก | 474 | 19.05 | 20.46 | **4.541** | 6.116 | 0.6403 | 1.419 | — / 4.54 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 25.21 | **4.542** | 6.300 | 0.4929 | 0.940 | — / 4.54 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.30 | **4.557** | 6.046 | 0.6552 | 1.683 | — / 4.56 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.73 | **4.595** | 6.109 | 0.5173 | 2.277 | — / 4.59 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 52.39 | **39.075** | 68.152 | 0.4213 | -25.064 | — / 39.08 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 29.79 | **24.538** | 47.345 | 0.3279 | -18.096 | — / 24.54 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.00 | **23.737** | 52.405 | 0.4532 | -13.160 | — / 23.74 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.28 | **21.753** | 38.861 | 0.5214 | -9.855 | — / 21.75 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.66 | **18.461** | 29.147 | 0.5845 | -7.456 | — / 18.46 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 31.73 | **13.872** | 17.686 | -0.9342 | 12.500 | — / 13.87 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 29.36 | **13.593** | 23.558 | 0.5157 | 7.024 | — / 13.59 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 33.97 | **13.402** | 27.785 | 0.5861 | -3.708 | — / 13.40 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.89 | **13.314** | 24.219 | 0.6009 | -2.925 | — / 13.31 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.44 | **13.129** | 18.491 | 0.3029 | 4.759 | — / 13.13 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 38.92 | **13.119** | 22.340 | 0.6716 | 1.459 | — / 13.12 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.76 | **12.716** | 22.079 | 0.4628 | -7.766 | — / 12.72 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 31.69 | **12.330** | 16.600 | 0.6725 | 1.479 | — / 12.33 |
| `OPENAQ_2328` | Natural Resources and Environment Office, Chiangrai | ภาคเหนือ | 476 | 28.09 | 28.63 | **12.295** | 22.696 | 0.5485 | 0.539 | — / 12.29 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 39.08 | **11.310** | 15.414 | 0.6659 | 2.675 | — / 11.31 |

## [v1] `itransformer` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.439** | Mean Station MAE: **7.613** | Median Station RMSE: **8.716**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.71 | **4.005** | 5.638 | 0.5265 | 1.569 | 4.06 / 3.94 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.76 | **4.318** | 6.026 | 0.3390 | 1.261 | 4.30 / 4.34 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.69 | **4.334** | 5.987 | 0.5363 | -0.262 | 4.32 / 4.35 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.54 | **4.590** | 6.326 | 0.4647 | 1.926 | 4.55 / 4.63 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.88 | **4.653** | 6.238 | 0.4510 | 2.665 | 4.82 / 4.46 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 17.92 | **4.664** | 5.838 | 0.2002 | 3.399 | 4.59 / 4.73 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.29 | **4.699** | 7.014 | 0.2974 | -0.345 | 4.67 / 4.72 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.08 | **4.811** | 6.503 | 0.4755 | 1.565 | 4.79 / 4.83 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.95 | **4.860** | 6.937 | 0.5611 | 0.295 | 4.87 / 4.85 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 21.07 | **4.906** | 6.916 | 0.6301 | -1.147 | 4.81 / 5.00 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.30 | **4.944** | 6.554 | 0.5476 | 2.115 | 4.91 / 4.98 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.40 | **4.979** | 6.931 | 0.3983 | 1.034 | 4.97 / 4.99 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.75 | **4.982** | 6.467 | 0.5246 | 2.429 | 4.97 / 4.99 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 15.81 | **5.003** | 6.099 | -0.5358 | 3.516 | 5.05 / 4.24 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.16 | **5.034** | 6.598 | 0.4590 | 2.721 | 4.99 / 5.08 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.71 | **36.264** | 62.311 | 0.5168 | -20.640 | 35.77 / 36.76 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 32.83 | **24.722** | 45.581 | 0.3684 | -14.244 | 24.31 / 25.14 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 37.70 | **24.290** | 54.741 | 0.4050 | -13.790 | 24.79 / 23.78 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.72 | **23.055** | 39.982 | 0.4934 | -8.462 | 23.13 / 22.98 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.74 | **18.269** | 29.469 | 0.5720 | -5.844 | 17.78 / 18.77 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 31.60 | **15.217** | 20.554 | 0.1351 | 8.944 | 15.15 / 15.29 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.35 | **14.899** | 24.541 | 0.6052 | 4.748 | 14.78 / 15.02 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 40.14 | **14.436** | 15.789 | -3.7233 | 14.404 | 14.22 / 14.66 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.88 | **13.736** | 26.269 | 0.5117 | -3.381 | 13.29 / 14.19 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.89 | **13.105** | 22.785 | 0.4291 | -7.750 | 13.13 / 13.07 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.58 | **13.069** | 22.501 | 0.5546 | 8.517 | 13.09 / 13.05 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 35.05 | **12.734** | 25.417 | 0.6501 | -2.571 | 12.47 / 13.00 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.48 | **12.565** | 15.243 | -2.1463 | 10.849 | 12.54 / 12.60 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.77 | **11.967** | 14.254 | -0.2568 | 10.502 | 12.02 / 11.91 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 30.94 | **11.819** | 16.212 | 0.6859 | 0.907 | 11.72 / 11.92 |

## [v1] `tabm` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.873** | Mean Station MAE: **7.911** | Median Station RMSE: **9.160**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.41 | **4.574** | 6.291 | 0.5139 | 1.973 | 4.57 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 16.65 | **5.043** | 7.195 | 0.2668 | -0.923 | 5.04 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 15.37 | **5.079** | 6.073 | -0.5120 | 3.337 | 5.08 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 19.30 | **5.136** | 6.940 | 0.3458 | 3.194 | 5.14 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 21.41 | **5.188** | 7.227 | 0.4710 | 1.723 | 5.19 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 20.21 | **5.224** | 7.019 | 0.3659 | 2.204 | 5.22 / — |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 458 | 20.70 | 21.95 | **5.235** | 7.190 | 0.5750 | 1.247 | 5.24 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.37 | **5.299** | 7.251 | 0.5231 | 0.798 | 5.30 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.83 | **5.356** | 7.403 | 0.5009 | 0.207 | 5.36 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.57 | **5.371** | 7.048 | 0.4725 | 2.353 | 5.37 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.96 | **5.391** | 7.078 | 0.3283 | 3.211 | 5.39 / — |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 481 | 11.65 | 15.49 | **5.393** | 6.778 | -0.9795 | 3.834 | 5.39 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 21.07 | **5.414** | 7.737 | 0.1098 | 2.889 | 5.41 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 24.21 | **5.431** | 7.506 | 0.4912 | 1.619 | 5.43 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 26.20 | **5.456** | 7.301 | 0.3639 | 2.631 | 5.46 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 61.08 | **37.674** | 61.026 | 0.5371 | -16.160 | 37.67 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 39.64 | **23.692** | 51.044 | 0.4841 | -12.173 | 23.69 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 32.10 | **23.107** | 43.757 | 0.4097 | -14.168 | 23.11 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 41.69 | **20.518** | 38.091 | 0.5402 | -9.539 | 20.52 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 41.73 | **20.033** | 33.231 | 0.4515 | -9.339 | 20.03 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 44.48 | **16.251** | 23.867 | 0.6280 | 6.736 | 16.25 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.19 | **14.199** | 24.074 | 0.3641 | -7.558 | 14.20 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 24.18 | **13.863** | 15.165 | -3.9367 | 13.676 | 13.86 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 24.85 | **13.363** | 17.257 | -0.7326 | -11.880 | 13.36 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 28.63 | **13.301** | 24.085 | 0.4856 | 6.838 | 13.30 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.17 | **13.225** | 18.882 | 0.2670 | 5.537 | 13.22 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 26.01 | **12.931** | 24.717 | 0.5499 | -1.702 | 12.93 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 28.92 | **12.325** | 18.732 | 0.5783 | -0.938 | 12.32 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.09 | **12.142** | 17.130 | 0.5045 | 5.785 | 12.14 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 39.45 | **11.980** | 14.096 | -1.3038 | 9.287 | 11.98 / — |

## [v1] `tabm` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **7.050** | Mean Station MAE: **8.128** | Median Station RMSE: **9.288**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.41 | **4.910** | 6.961 | 0.3079 | -0.228 | 5.04 / 4.77 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 15.43 | **5.093** | 6.090 | -0.4155 | 3.207 | 5.08 / 5.36 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.55 | **5.140** | 6.912 | 0.4063 | 3.115 | 4.57 / 5.72 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 902 | 20.65 | 21.86 | **5.247** | 7.118 | 0.5793 | 1.207 | 5.24 / 5.26 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 951 | 11.77 | 15.25 | **5.267** | 6.702 | -0.9657 | 3.482 | 5.39 / 5.14 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 20.15 | **5.339** | 7.100 | 0.3479 | 2.203 | 5.22 / 5.46 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.35 | **5.377** | 7.360 | 0.5059 | 0.693 | 5.36 / 5.40 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 18.39 | **5.392** | 7.147 | 0.0056 | 3.437 | 5.59 / 5.17 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 21.16 | **5.456** | 7.752 | 0.1050 | 3.021 | 5.41 / 5.50 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.91 | **5.541** | 7.288 | 0.4407 | 2.733 | 5.37 / 5.71 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 20.27 | **5.563** | 7.583 | 0.3464 | 2.947 | 5.58 / 5.55 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 24.15 | **5.563** | 7.436 | 0.5477 | 0.795 | 5.62 / 5.51 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.87 | **5.611** | 7.720 | 0.4552 | 2.338 | 5.43 / 5.79 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 24.01 | **5.645** | 7.660 | 0.4618 | 3.275 | 5.63 / 5.66 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 20.01 | **5.647** | 7.635 | 0.1775 | 3.793 | 5.14 / 6.24 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 58.11 | **41.340** | 66.681 | 0.4466 | -19.234 | 37.67 / 45.01 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.22 | **24.937** | 52.506 | 0.4526 | -12.268 | 23.69 / 26.21 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 31.28 | **24.499** | 45.585 | 0.3683 | -15.793 | 23.11 / 25.92 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.05 | **21.371** | 39.584 | 0.5035 | -11.136 | 20.52 / 22.23 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 40.96 | **20.630** | 33.883 | 0.4341 | -10.624 | 20.03 / 21.25 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.51 | **16.640** | 24.736 | 0.5989 | 4.906 | 16.25 / 17.04 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.83 | **13.767** | 23.077 | 0.4144 | -7.806 | 14.20 / 13.34 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.44 | **13.733** | 24.110 | 0.4886 | 6.382 | 13.30 / 14.18 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.91 | **13.534** | 18.735 | 0.2814 | 6.246 | 13.22 / 13.85 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.84 | **13.427** | 26.753 | 0.4935 | -3.418 | 12.93 / 13.94 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 33.32 | **12.682** | 26.137 | 0.6300 | -4.305 | 11.83 / 13.54 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.87 | **12.592** | 15.085 | -3.3113 | 11.135 | 14.31 / 10.78 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 22.46 | **12.492** | 14.226 | -3.1616 | 11.945 | 13.86 / 10.97 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.73 | **12.304** | 18.664 | 0.5837 | -2.299 | 12.32 / 12.28 |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 502 | 36.54 | 26.70 | **12.251** | 15.744 | -0.4719 | -9.846 | 13.36 / 11.12 |

## [v1] `tabm` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **7.128** | Mean Station MAE: **8.380** | Median Station RMSE: **9.480**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 18.20 | **4.772** | 6.708 | 0.3514 | 0.497 | — / 4.77 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 470 | 11.89 | 15.01 | **5.138** | 6.623 | -0.9535 | 3.122 | — / 5.14 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 54 | 19.07 | 17.50 | **5.149** | 8.705 | -0.1439 | -1.573 | — / 5.15 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 18.16 | **5.173** | 6.680 | 0.1086 | 3.041 | — / 5.17 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 21.76 | **5.259** | 7.042 | 0.5838 | 1.166 | — / 5.26 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.87 | **5.398** | 7.317 | 0.5109 | 1.181 | — / 5.40 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 20.09 | **5.456** | 7.182 | 0.3293 | 2.202 | — / 5.46 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 21.25 | **5.501** | 7.767 | 0.0998 | 3.160 | — / 5.50 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.64 | **5.509** | 7.309 | 0.5645 | 0.263 | — / 5.51 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 20.25 | **5.546** | 7.674 | 0.3020 | 3.014 | — / 5.55 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 18.35 | **5.568** | 6.792 | -1.1371 | 3.889 | — / 5.57 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 19.53 | **5.597** | 7.321 | -0.0620 | 4.171 | — / 5.60 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 24.30 | **5.655** | 7.787 | 0.4280 | 3.685 | — / 5.66 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 21.27 | **5.715** | 7.524 | 0.4089 | 3.121 | — / 5.71 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 19.71 | **5.719** | 7.494 | 0.2937 | 4.283 | — / 5.72 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 55.15 | **45.006** | 71.892 | 0.3560 | -22.308 | — / 45.01 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.80 | **26.209** | 53.958 | 0.4203 | -12.364 | — / 26.21 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 30.43 | **25.918** | 47.374 | 0.3271 | -17.449 | — / 25.92 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 38.39 | **22.231** | 41.032 | 0.4665 | -12.743 | — / 22.23 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 40.16 | **21.253** | 34.549 | 0.4162 | -11.963 | — / 21.25 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.52 | **17.035** | 25.587 | 0.5692 | 3.050 | — / 17.04 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 42.54 | **14.450** | 17.175 | -2.8860 | 13.109 | — / 14.45 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 28.25 | **14.175** | 24.136 | 0.4916 | 5.915 | — / 14.18 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.64 | **13.935** | 28.686 | 0.4400 | -5.172 | — / 13.94 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.66 | **13.850** | 18.582 | 0.2961 | 6.974 | — / 13.85 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 32.06 | **13.538** | 28.299 | 0.5706 | -5.616 | — / 13.54 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 47.50 | **13.486** | 17.621 | 0.6700 | 4.948 | — / 13.49 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.48 | **13.338** | 22.044 | 0.4645 | -8.051 | — / 13.34 |
| `OPENAQ_225692` | Health Promotion Hospital Sob Pad, Lampang | ภาคเหนือ | 136 | 39.95 | 36.47 | **12.520** | 18.189 | 0.6047 | -3.476 | — / 12.52 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 38.50 | **12.425** | 17.504 | 0.5691 | 2.092 | — / 12.43 |

## [v1] `tabm` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.998** | Mean Station MAE: **8.074** | Median Station RMSE: **9.165**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 15.26 | **4.878** | 5.935 | -0.3443 | 3.036 | 4.89 / 4.57 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.89 | **4.879** | 7.016 | 0.2970 | -0.747 | 4.88 / 4.88 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.23 | **4.945** | 6.630 | 0.4314 | 1.284 | 4.89 / 5.00 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.66 | **5.015** | 6.670 | 0.4471 | 3.228 | 4.82 / 5.22 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.97 | **5.093** | 7.056 | 0.3340 | 2.352 | 4.76 / 5.43 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.77 | **5.139** | 7.398 | 0.1849 | 2.627 | 4.99 / 5.30 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.13 | **5.152** | 7.270 | 0.5180 | 0.471 | 5.08 / 5.22 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.81 | **5.213** | 7.177 | -0.0030 | 2.858 | 4.99 / 5.46 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.32 | **5.310** | 7.480 | 0.2992 | 0.958 | 5.31 / 5.31 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.52 | **5.310** | 7.186 | 0.2715 | 3.306 | 4.92 / 5.76 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.86 | **5.333** | 7.176 | 0.4146 | 2.541 | 5.13 / 5.54 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 19.36 | **5.361** | 7.244 | 0.4285 | 2.360 | 5.16 / 5.57 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.47 | **5.440** | 7.434 | 0.4932 | 2.737 | 5.26 / 5.63 |
| `OPENAQ_368405` | Bang Khae Phirom Park | ภาคกลางและตะวันตก | 936 | 16.45 | 19.56 | **5.442** | 7.533 | 0.2456 | 3.110 | 5.32 / 5.56 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.59 | **5.497** | 7.257 | 0.4576 | 2.002 | 5.41 / 5.58 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.68 | **43.341** | 70.198 | 0.3867 | -22.669 | 41.01 / 45.68 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.78 | **26.121** | 53.476 | 0.4322 | -11.712 | 24.48 / 27.80 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 32.43 | **25.582** | 46.216 | 0.3507 | -14.641 | 23.99 / 27.20 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.18 | **23.000** | 41.651 | 0.4503 | -11.999 | 21.67 / 24.34 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.14 | **20.919** | 33.273 | 0.4544 | -8.444 | 19.46 / 22.44 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.05 | **16.339** | 24.642 | 0.6020 | 3.446 | 15.70 / 16.99 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 39.02 | **15.036** | 17.430 | -4.7559 | 13.277 | 14.96 / 15.12 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.34 | **14.245** | 27.508 | 0.4645 | -2.922 | 13.22 / 15.29 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 31.80 | **13.620** | 28.009 | 0.5751 | -5.821 | 13.03 / 14.21 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.58 | **13.524** | 22.505 | 0.4431 | -7.056 | 13.83 / 13.22 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.33 | **13.333** | 18.758 | 0.2796 | 5.675 | 12.95 / 13.72 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 26.97 | **13.177** | 23.543 | 0.5124 | 4.908 | 11.62 / 14.77 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 39.75 | **12.907** | 17.558 | 0.5700 | 3.316 | 12.50 / 13.32 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 35.06 | **12.851** | 17.374 | 0.4978 | 5.480 | 12.08 / 13.66 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 28.77 | **12.482** | 18.324 | 0.5987 | -1.266 | 12.38 / 12.59 |

## [v1] `tabm` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.678** | Mean Station MAE: **7.766** | Median Station RMSE: **8.886**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.96 | **4.596** | 6.527 | 0.3664 | 1.783 | 4.60 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 18.40 | **4.612** | 6.618 | 0.3798 | 0.823 | 4.61 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.76 | **4.766** | 6.378 | 0.4476 | 2.663 | 4.77 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.97 | **4.792** | 6.523 | 0.4295 | 2.221 | 4.79 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.95 | **4.796** | 6.966 | 0.5581 | 0.332 | 4.80 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.01 | **4.851** | 6.691 | 0.4238 | 1.009 | 4.85 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.30 | **4.876** | 7.022 | 0.5547 | 0.708 | 4.88 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 18.22 | **4.891** | 6.486 | 0.4832 | 2.776 | 4.89 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 18.17 | **4.916** | 6.205 | 0.2666 | 3.363 | 4.92 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.13 | **4.974** | 6.799 | 0.5867 | 1.281 | 4.97 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.16 | **4.992** | 6.983 | 0.5576 | -0.404 | 4.99 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.97 | **5.020** | 6.888 | 0.6104 | -0.371 | 5.02 / — |
| `OPENAQ_354124` | Hua Hin Weather Station Prachuap Khiri Khan Meteorological Station | ภาคกลางและตะวันตก | 472 | 14.69 | 18.00 | **5.029** | 6.607 | 0.3256 | 3.314 | 5.03 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.25 | **5.038** | 7.107 | 0.5242 | -0.457 | 5.04 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.80 | **5.059** | 7.078 | 0.4023 | 1.232 | 5.06 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.35 | **37.269** | 62.250 | 0.5183 | -18.882 | 37.27 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 30.02 | **25.611** | 47.061 | 0.3172 | -16.255 | 25.61 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 38.16 | **24.930** | 53.609 | 0.4309 | -13.659 | 24.93 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 38.99 | **22.520** | 41.533 | 0.4534 | -12.236 | 22.52 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 42.64 | **19.666** | 31.773 | 0.4986 | -8.425 | 19.67 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 38.00 | **15.630** | 24.768 | 0.5994 | 0.259 | 15.63 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 33.66 | **14.504** | 28.769 | 0.5471 | -3.912 | 14.50 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 22.13 | **14.106** | 28.268 | 0.4113 | -5.585 | 14.11 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.84 | **14.046** | 24.102 | 0.3626 | -7.901 | 14.05 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 28.19 | **13.275** | 19.400 | 0.5476 | -1.665 | 13.28 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 26.53 | **13.048** | 19.010 | 0.2570 | 3.897 | 13.05 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.26 | **12.862** | 17.223 | 0.4992 | 5.952 | 12.86 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 39.52 | **12.636** | 14.770 | -2.0345 | 9.699 | 12.64 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 27.17 | **12.240** | 22.611 | 0.5466 | 5.379 | 12.24 / — |
| `OPENAQ_225666` | Phayao Provincial, Phayao | ภาคเหนือ | 481 | 33.29 | 29.22 | **12.240** | 22.931 | 0.5939 | -4.067 | 12.24 / — |

## [v1] `tabm` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.867** | Mean Station MAE: **8.066** | Median Station RMSE: **9.262**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 18.05 | **4.629** | 6.648 | 0.3688 | 0.409 | 4.61 / 4.65 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.03 | **4.774** | 6.749 | 0.3216 | 1.893 | 4.60 / 4.96 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 18.18 | **4.826** | 6.175 | 0.2576 | 3.223 | 4.92 / 4.73 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.61 | **4.828** | 6.662 | 0.4259 | 0.656 | 4.85 / 4.80 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.99 | **4.925** | 6.627 | 0.2007 | 2.488 | 5.22 / 4.62 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.30 | **4.983** | 6.612 | 0.3832 | 3.084 | 4.77 / 5.24 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.78 | **5.036** | 7.298 | 0.5142 | 0.127 | 4.80 / 5.28 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.22 | **5.099** | 6.963 | 0.5553 | 1.486 | 4.97 / 5.23 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.09 | **5.124** | 6.953 | 0.3533 | 2.468 | 4.79 / 5.46 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.43 | **5.180** | 7.138 | 0.3682 | 1.919 | 5.06 / 5.31 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.81 | **5.202** | 7.392 | 0.5005 | 1.271 | 4.88 / 5.53 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.18 | **5.212** | 6.946 | 0.4919 | 1.993 | 5.17 / 5.25 |
| `OPENAQ_354124` | Hua Hin Weather Station Prachuap Khiri Khan Meteorological Station | ภาคกลางและตะวันตก | 916 | 14.72 | 18.24 | **5.255** | 6.758 | 0.2804 | 3.516 | 5.03 / 5.50 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.97 | **5.275** | 6.848 | 0.4892 | 1.967 | 5.27 / 5.28 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.55 | **5.296** | 6.924 | 0.4042 | 3.118 | 4.89 / 5.71 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.96 | **40.942** | 68.034 | 0.4240 | -22.390 | 37.27 / 44.61 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 30.02 | **26.377** | 47.908 | 0.3023 | -17.048 | 25.61 / 27.16 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 37.70 | **26.341** | 55.939 | 0.3787 | -13.796 | 24.93 / 27.78 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.04 | **24.213** | 43.257 | 0.4070 | -11.139 | 22.52 / 25.92 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.81 | **20.751** | 33.031 | 0.4623 | -8.775 | 19.67 / 21.88 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 36.55 | **16.198** | 25.755 | 0.5652 | -1.057 | 15.63 / 16.77 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 33.88 | **15.352** | 30.048 | 0.5110 | -3.746 | 14.50 / 16.21 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.87 | **14.892** | 28.819 | 0.4123 | -4.392 | 14.11 / 15.70 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.82 | **13.990** | 23.825 | 0.5006 | 6.759 | 12.24 / 15.78 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.68 | **13.965** | 23.620 | 0.3865 | -7.957 | 14.05 / 13.88 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 28.35 | **13.824** | 20.109 | 0.5167 | -1.681 | 13.28 / 14.38 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.81 | **13.677** | 15.991 | -2.4626 | 10.177 | 12.64 / 14.81 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.18 | **13.339** | 18.902 | 0.2685 | 4.519 | 13.05 / 13.64 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 39.44 | **12.834** | 17.228 | 0.5860 | 3.004 | 12.04 / 13.64 |
| `OPENAQ_2328` | Natural Resources and Environment Office, Chiangrai | ภาคเหนือ | 950 | 28.09 | 27.55 | **12.831** | 23.397 | 0.5184 | -0.537 | 12.10 / 13.56 |

## [v1] `tabm` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **7.149** | Mean Station MAE: **8.460** | Median Station RMSE: **9.573**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.26 | **4.618** | 6.238 | 0.2289 | 1.904 | — / 4.62 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.68 | **4.647** | 6.680 | 0.3570 | -0.023 | — / 4.65 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 18.19 | **4.727** | 6.142 | 0.2463 | 3.066 | — / 4.73 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.19 | **4.805** | 6.633 | 0.4280 | 0.299 | — / 4.80 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.10 | **4.962** | 6.975 | 0.2741 | 2.010 | — / 4.96 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.96 | **5.196** | 7.101 | 0.4024 | 1.728 | — / 5.20 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.31 | **5.231** | 7.132 | 0.5203 | 1.702 | — / 5.23 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 19.92 | **5.235** | 6.873 | 0.3016 | 3.572 | — / 5.24 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.12 | **5.255** | 7.083 | 0.4761 | 1.968 | — / 5.25 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.61 | **5.276** | 7.618 | 0.4699 | -0.079 | — / 5.28 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 466 | 16.92 | 19.00 | **5.281** | 6.869 | 0.4871 | 2.080 | — / 5.28 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 26.09 | **5.307** | 7.201 | 0.3293 | 2.640 | — / 5.31 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 25.41 | **5.332** | 7.590 | 0.2639 | 1.135 | — / 5.33 |
| `OPENAQ_225595` | Bang Bon 5 Market | ภาคกลางและตะวันตก | 486 | 21.55 | 22.90 | **5.354** | 7.367 | 0.4199 | 1.349 | — / 5.35 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 20.20 | **5.460** | 7.365 | 0.2761 | 2.717 | — / 5.46 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 51.56 | **44.614** | 73.364 | 0.3294 | -25.898 | — / 44.61 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 37.23 | **27.781** | 58.222 | 0.3251 | -13.936 | — / 27.78 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 30.03 | **27.158** | 48.756 | 0.2872 | -17.856 | — / 27.16 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.10 | **25.917** | 44.926 | 0.3604 | -10.035 | — / 25.92 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.98 | **21.880** | 34.291 | 0.4249 | -9.140 | — / 21.88 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 35.08 | **16.774** | 26.719 | 0.5302 | -2.391 | — / 16.77 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 34.09 | **16.206** | 31.282 | 0.4753 | -3.580 | — / 16.21 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.51 | **15.777** | 25.005 | 0.4543 | 8.169 | — / 15.78 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.64 | **15.696** | 29.372 | 0.4129 | -3.172 | — / 15.70 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 40.12 | **14.811** | 17.223 | -2.9078 | 10.697 | — / 14.81 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 28.52 | **14.377** | 20.798 | 0.4859 | -1.698 | — / 14.38 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.52 | **13.884** | 23.132 | 0.4103 | -8.013 | — / 13.88 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 39.73 | **13.642** | 18.374 | 0.5252 | 3.326 | — / 13.64 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.84 | **13.638** | 18.791 | 0.2802 | 5.158 | — / 13.64 |
| `OPENAQ_2328` | Natural Resources and Environment Office, Chiangrai | ภาคเหนือ | 476 | 28.09 | 27.39 | **13.561** | 24.996 | 0.4524 | -0.701 | — / 13.56 |

## [v1] `tabm` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.883** | Mean Station MAE: **8.069** | Median Station RMSE: **9.137**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.04 | **4.413** | 6.465 | 0.4031 | -0.601 | 4.28 / 4.56 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.41 | **4.582** | 6.497 | 0.3712 | 1.270 | 4.46 / 4.71 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.89 | **4.663** | 6.544 | 0.4461 | -0.064 | 4.65 / 4.68 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.59 | **4.701** | 6.484 | 0.2348 | 2.091 | 4.59 / 4.81 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.24 | **4.800** | 6.508 | 0.4335 | 1.621 | 4.62 / 4.98 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 18.50 | **4.946** | 6.208 | 0.2497 | 3.548 | 4.82 / 5.08 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.97 | **4.969** | 6.947 | 0.4016 | 1.458 | 5.04 / 4.89 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.11 | **4.986** | 6.418 | 0.4189 | 2.900 | 5.03 / 4.94 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.12 | **5.137** | 6.980 | 0.4462 | 1.795 | 5.16 / 5.12 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.76 | **5.141** | 7.165 | 0.3570 | 0.396 | 5.13 / 5.16 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.64 | **5.161** | 6.741 | 0.5050 | 1.637 | 5.12 / 5.21 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.87 | **5.172** | 7.213 | 0.5743 | -0.484 | 4.98 / 5.36 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.40 | **5.283** | 7.501 | 0.4868 | 0.745 | 5.14 / 5.42 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 901 | 24.13 | 23.34 | **5.327** | 7.770 | 0.5152 | -0.784 | 5.37 / 5.28 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.16 | **5.343** | 7.385 | 0.5136 | 0.475 | 5.17 / 5.52 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.71 | **41.905** | 71.372 | 0.3660 | -24.638 | 39.33 / 44.48 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 38.45 | **26.997** | 56.817 | 0.3591 | -13.042 | 26.62 / 27.38 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 32.38 | **26.772** | 47.300 | 0.3199 | -14.691 | 25.27 / 28.30 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.07 | **25.289** | 43.730 | 0.3940 | -9.109 | 23.84 / 26.75 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.33 | **21.135** | 33.077 | 0.4607 | -8.254 | 19.73 / 22.60 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 37.67 | **16.688** | 26.264 | 0.5478 | 0.060 | 16.21 / 17.17 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.40 | **15.364** | 28.997 | 0.4050 | -3.860 | 14.52 / 16.23 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 34.16 | **15.155** | 29.734 | 0.5211 | -3.466 | 13.96 / 16.36 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.97 | **13.847** | 23.131 | 0.4117 | -7.664 | 13.95 / 13.74 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.74 | **13.632** | 23.513 | 0.5137 | 5.683 | 11.90 / 15.40 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 28.02 | **13.596** | 19.967 | 0.5235 | -2.014 | 13.00 / 14.20 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.17 | **13.128** | 18.698 | 0.2842 | 4.515 | 13.22 / 13.03 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 34.57 | **12.908** | 17.815 | 0.4719 | 4.992 | 12.13 / 13.73 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 40.24 | **12.835** | 17.288 | 0.5831 | 3.803 | 12.22 / 13.46 |
| `OPENAQ_225666` | Phayao Provincial, Phayao | ภาคเหนือ | 947 | 33.44 | 27.32 | **12.736** | 24.279 | 0.5519 | -6.119 | 12.43 / 13.05 |

## [v1] `temporal_ir_net` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.933** | Mean Station MAE: **6.806** | Median Station RMSE: **7.841**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.23 | **3.900** | 5.221 | 0.6651 | 1.790 | 3.90 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.15 | **4.149** | 5.588 | 0.5980 | 0.148 | 4.15 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.92 | **4.248** | 5.729 | 0.6414 | 1.510 | 4.25 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.14 | **4.292** | 5.862 | 0.6882 | 0.568 | 4.29 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 21.55 | **4.392** | 5.730 | 0.6620 | 1.963 | 4.39 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.45 | **4.430** | 5.649 | 0.7379 | -0.883 | 4.43 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 15.09 | **4.478** | 5.276 | -0.1414 | 3.062 | 4.48 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.38 | **4.502** | 6.108 | 0.7850 | -0.203 | 4.50 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 21.09 | **4.613** | 6.299 | 0.4679 | 3.338 | 4.61 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 24.33 | **4.635** | 6.126 | 0.7439 | 0.645 | 4.63 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 25.69 | **4.659** | 6.393 | 0.6510 | 0.498 | 4.66 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 21.34 | **4.673** | 6.649 | 0.5974 | 1.719 | 4.67 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 24.45 | **4.690** | 6.531 | 0.6147 | 1.854 | 4.69 / — |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 430 | 19.09 | 20.62 | **4.718** | 6.221 | 0.7872 | 1.527 | 4.72 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 24.39 | **4.747** | 6.545 | 0.5964 | 1.676 | 4.75 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 61.89 | **33.464** | 57.301 | 0.5918 | -15.350 | 33.46 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 36.45 | **20.608** | 39.273 | 0.5245 | -9.826 | 20.61 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 44.02 | **18.076** | 41.219 | 0.6636 | -7.792 | 18.08 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 50.12 | **17.145** | 24.762 | 0.5996 | 12.374 | 17.14 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.95 | **15.670** | 24.413 | 0.7040 | -5.111 | 15.67 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 44.82 | **14.454** | 25.744 | 0.7900 | -6.409 | 14.45 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.33 | **13.805** | 24.203 | 0.4805 | 10.541 | 13.80 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.27 | **13.452** | 22.830 | 0.4281 | -7.472 | 13.45 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.61 | **12.092** | 16.944 | 0.4098 | 4.976 | 12.09 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 24.05 | **11.555** | 23.431 | 0.5955 | -3.663 | 11.55 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 42.60 | **10.631** | 15.127 | 0.6834 | 6.138 | 10.63 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.43 | **10.523** | 17.487 | 0.4837 | 8.120 | 10.52 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 27.36 | **9.657** | 11.457 | 0.1877 | 8.042 | 9.66 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.44 | **9.628** | 15.291 | 0.7190 | -2.415 | 9.63 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 30.57 | **9.622** | 14.399 | 0.5374 | 1.042 | 9.62 / — |

## [v1] `temporal_ir_net` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.053** | Mean Station MAE: **6.923** | Median Station RMSE: **8.009**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.71 | **4.063** | 5.313 | 0.6492 | 2.272 | 3.90 / 4.23 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.74 | **4.213** | 5.689 | 0.5813 | 0.794 | 4.15 / 4.28 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 18.41 | **4.318** | 6.179 | 0.4548 | 0.770 | 4.77 / 3.85 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.78 | **4.363** | 5.866 | 0.6931 | 1.095 | 4.29 / 4.44 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.39 | **4.411** | 5.639 | 0.7398 | -0.969 | 4.43 / 4.39 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 15.21 | **4.523** | 5.377 | -0.1034 | 2.982 | 4.48 / 5.42 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 26.37 | **4.548** | 6.163 | 0.7791 | -0.102 | 4.50 / 4.59 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.58 | **4.573** | 6.088 | 0.7481 | 0.881 | 4.63 / 4.51 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.71 | **4.591** | 6.261 | 0.6619 | 0.510 | 4.66 / 4.52 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.71 | **4.593** | 6.101 | 0.5770 | 2.390 | 4.25 / 4.94 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.99 | **4.601** | 6.138 | 0.6033 | 2.812 | 4.75 / 4.45 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 21.45 | **4.607** | 6.498 | 0.6149 | 1.790 | 4.67 / 4.54 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.87 | **4.616** | 5.994 | 0.6300 | 2.283 | 4.39 / 4.84 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 20.65 | **4.675** | 6.336 | 0.7778 | 1.546 | 4.72 / 4.63 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 21.12 | **4.714** | 6.357 | 0.4595 | 3.501 | 4.61 / 4.82 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 58.41 | **34.357** | 59.606 | 0.5578 | -18.941 | 33.46 / 35.25 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.24 | **20.858** | 39.687 | 0.5212 | -10.829 | 20.61 / 21.11 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.74 | **19.065** | 42.968 | 0.6334 | -9.751 | 18.08 / 20.07 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.54 | **16.073** | 25.630 | 0.6762 | -7.044 | 15.67 / 16.49 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 48.98 | **15.611** | 22.818 | 0.6587 | 11.379 | 17.14 / 14.06 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.76 | **15.459** | 29.098 | 0.7317 | -9.423 | 14.45 / 16.47 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 38.77 | **13.610** | 15.590 | -3.6052 | 13.027 | 17.56 / 9.46 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.27 | **13.280** | 22.171 | 0.4595 | -6.364 | 13.45 / 13.11 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.16 | **13.252** | 23.274 | 0.5235 | 10.094 | 13.80 / 12.69 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.55 | **12.183** | 24.439 | 0.5773 | -4.710 | 11.55 / 12.82 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.63 | **11.874** | 16.592 | 0.4364 | 4.973 | 12.09 / 11.65 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.46 | **10.336** | 14.543 | 0.7050 | 5.028 | 10.63 / 10.03 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 21.49 | **10.290** | 11.374 | -5.5017 | 10.146 | 8.64 / 11.95 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.45 | **10.272** | 11.765 | -0.8743 | 9.825 | 9.55 / 11.06 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 34.83 | **9.927** | 16.422 | 0.5513 | 5.252 | 10.52 / 9.30 |

## [v1] `temporal_ir_net` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.112** | Mean Station MAE: **7.008** | Median Station RMSE: **8.127**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.20 | **3.849** | 5.571 | 0.5527 | -0.497 | — / 3.85 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.55 | **4.069** | 5.562 | 0.3871 | 2.192 | — / 4.07 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 18.19 | **4.230** | 5.406 | 0.6325 | 2.766 | — / 4.23 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 19.34 | **4.278** | 5.790 | 0.5641 | 1.449 | — / 4.28 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.32 | **4.393** | 5.629 | 0.7418 | -1.056 | — / 4.39 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.46 | **4.437** | 5.871 | 0.6980 | 1.647 | — / 4.44 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.81 | **4.448** | 5.961 | 0.6289 | 2.665 | — / 4.45 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.84 | **4.510** | 6.049 | 0.7523 | 1.119 | — / 4.51 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.73 | **4.522** | 6.123 | 0.6733 | 0.522 | — / 4.52 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.94 | **4.529** | 5.783 | 0.7677 | 1.800 | — / 4.53 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 21.55 | **4.541** | 6.343 | 0.6325 | 1.861 | — / 4.54 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 26.36 | **4.595** | 6.219 | 0.7729 | -0.000 | — / 4.59 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.68 | **4.630** | 6.451 | 0.7682 | 1.566 | — / 4.63 |
| `OPENAQ_225590` | Sai Mai District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 24.16 | 25.11 | **4.703** | 6.373 | 0.6734 | 0.946 | — / 4.70 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 24.58 | **4.735** | 6.393 | 0.6227 | 2.364 | — / 4.74 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 54.93 | **35.249** | 61.824 | 0.5238 | -22.531 | — / 35.25 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 36.03 | **21.113** | 40.105 | 0.5177 | -11.850 | — / 21.11 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.41 | **20.075** | 44.683 | 0.6025 | -11.751 | — / 20.07 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 43.06 | **16.493** | 26.838 | 0.6477 | -9.057 | — / 16.49 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 38.67 | **16.472** | 32.122 | 0.6730 | -12.458 | — / 16.47 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 47.84 | **14.056** | 20.660 | 0.7191 | 10.369 | — / 14.06 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 29.27 | **13.109** | 21.498 | 0.4907 | -5.266 | — / 13.11 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.03 | **12.825** | 25.429 | 0.5600 | -5.781 | — / 12.82 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 31.98 | **12.687** | 22.284 | 0.5666 | 9.637 | — / 12.69 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 23.41 | **11.953** | 12.921 | -7.3330 | 11.935 | — / 11.95 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.66 | **11.650** | 16.223 | 0.4635 | 4.971 | — / 11.65 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 40.27 | **11.058** | 12.281 | -0.9869 | 10.839 | — / 11.06 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 25.81 | **10.702** | 12.831 | -3.6095 | 10.534 | — / 10.70 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 24.40 | **10.325** | 40.925 | 0.0160 | -0.152 | — / 10.32 |
| `OPENAQ_225640` | Library under King Taksin Bridge | ภาคกลางและตะวันตก | 486 | 17.69 | 27.46 | **10.166** | 11.501 | -0.0824 | 9.765 | — / 10.17 |

## [v1] `temporal_ir_net` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.970** | Mean Station MAE: **6.819** | Median Station RMSE: **7.979**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.13 | **3.577** | 4.694 | 0.7261 | 1.694 | 3.69 / 3.46 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.08 | **4.033** | 5.459 | 0.4575 | 1.581 | 4.11 / 3.95 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.36 | **4.158** | 5.642 | 0.5882 | 0.409 | 4.16 / 4.16 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.35 | **4.323** | 5.813 | 0.6520 | 1.766 | 4.41 / 4.24 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.51 | **4.340** | 5.805 | 0.6996 | 0.821 | 4.28 / 4.41 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.29 | **4.344** | 5.666 | 0.7373 | -0.071 | 4.43 / 4.26 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.21 | **4.402** | 6.134 | 0.5723 | 1.884 | 4.44 / 4.36 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.40 | **4.443** | 5.847 | 0.3344 | 2.441 | 4.40 / 4.49 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.19 | **4.451** | 5.976 | 0.7573 | 0.485 | 4.51 / 4.39 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.60 | **4.471** | 6.313 | 0.6344 | 2.868 | 4.38 / 4.57 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.38 | **4.520** | 6.358 | 0.4593 | 2.765 | 4.48 / 4.56 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.40 | **4.535** | 6.464 | 0.4033 | -1.239 | 4.59 / 4.48 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 23.58 | **4.537** | 6.500 | 0.7992 | 1.980 | 4.56 / 4.51 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.38 | **4.545** | 5.802 | 0.7658 | 1.254 | 4.65 / 4.44 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.73 | **4.609** | 6.316 | 0.5799 | 2.544 | 4.60 / 4.61 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.93 | **32.227** | 56.703 | 0.5999 | -22.418 | 31.69 / 32.77 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 35.91 | **20.089** | 39.012 | 0.5374 | -11.161 | 19.49 / 20.70 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 42.94 | **18.701** | 42.280 | 0.6451 | -8.552 | 18.33 / 19.08 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.67 | **15.797** | 30.548 | 0.7043 | -11.511 | 15.77 / 15.82 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.78 | **15.647** | 26.097 | 0.6643 | -8.798 | 15.16 / 16.16 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.71 | **13.616** | 22.658 | 0.4354 | -6.930 | 13.67 / 13.56 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 46.90 | **13.117** | 20.107 | 0.7350 | 9.298 | 12.98 / 13.26 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.26 | **13.083** | 23.452 | 0.5162 | 10.203 | 12.97 / 13.20 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.02 | **12.690** | 17.577 | 0.3675 | 6.359 | 12.63 / 12.75 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 41.23 | **11.885** | 13.658 | -1.5259 | 11.600 | 11.48 / 12.33 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.21 | **11.618** | 12.772 | -2.0909 | 10.473 | 11.18 / 12.08 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.46 | **11.560** | 22.698 | 0.6354 | -4.798 | 11.16 / 11.97 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.94 | **11.174** | 15.638 | 0.6589 | 6.511 | 11.34 / 11.01 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.47 | **11.152** | 18.026 | 0.4594 | 8.886 | 11.28 / 11.02 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.37 | **10.278** | 12.283 | -0.7348 | 9.387 | 10.24 / 10.32 |

## [v1] `temporal_ir_net` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.825** | Mean Station MAE: **6.772** | Median Station RMSE: **8.036**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.17 | **3.664** | 5.245 | 0.6459 | -0.838 | 3.66 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.19 | **3.772** | 5.157 | 0.6388 | 1.087 | 3.77 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.89 | **3.848** | 5.488 | 0.5521 | 1.709 | 3.85 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.69 | **3.865** | 5.259 | 0.5330 | 1.045 | 3.87 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.33 | **3.923** | 5.683 | 0.5670 | 1.579 | 3.92 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.26 | **4.077** | 5.938 | 0.6848 | 1.405 | 4.08 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.31 | **4.177** | 6.117 | 0.5912 | 0.906 | 4.18 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.16 | **4.186** | 5.790 | 0.6358 | 0.919 | 4.19 / — |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 484 | 18.93 | 21.15 | **4.219** | 6.004 | 0.5367 | 2.215 | 4.22 / — |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 478 | 17.08 | 18.53 | **4.229** | 5.649 | 0.6517 | 1.442 | 4.23 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.28 | **4.230** | 6.167 | 0.5325 | 0.820 | 4.23 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.43 | **4.254** | 5.935 | 0.5673 | 1.984 | 4.25 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.52 | **4.316** | 5.930 | 0.6265 | 1.310 | 4.32 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 22.84 | **4.327** | 6.443 | 0.6234 | -0.724 | 4.33 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.49 | **4.367** | 6.479 | 0.5874 | 0.799 | 4.37 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 56.45 | **30.927** | 56.454 | 0.6038 | -20.786 | 30.93 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 30.77 | **22.632** | 43.830 | 0.4078 | -15.508 | 22.63 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 41.76 | **21.420** | 47.612 | 0.5511 | -10.058 | 21.42 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.08 | **18.375** | 32.887 | 0.6573 | -11.147 | 18.38 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 46.24 | **15.357** | 23.813 | 0.7184 | -4.821 | 15.36 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 25.30 | **14.295** | 16.322 | -12.5047 | 14.092 | 14.29 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.19 | **12.802** | 21.865 | 0.4754 | -7.556 | 12.80 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 40.73 | **12.732** | 15.169 | -2.2007 | 10.918 | 12.73 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.67 | **12.221** | 19.708 | 0.7464 | 3.929 | 12.22 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.16 | **11.996** | 16.754 | 0.4229 | 5.524 | 12.00 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 22.52 | **11.169** | 22.326 | 0.6328 | -5.201 | 11.17 / — |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 206 | 15.98 | 25.46 | **11.148** | 13.379 | -3.4663 | 9.478 | 11.15 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 32.29 | **10.766** | 16.044 | 0.4257 | 2.758 | 10.77 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 21.89 | **10.623** | 14.552 | -8.4157 | 7.438 | 10.62 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.07 | **10.541** | 15.739 | 0.7023 | -2.789 | 10.54 / — |

## [v1] `temporal_ir_net` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.793** | Mean Station MAE: **6.796** | Median Station RMSE: **7.986**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.20 | **3.623** | 5.140 | 0.6064 | 1.064 | 3.85 / 3.39 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.99 | **3.672** | 5.240 | 0.6448 | -0.960 | 3.66 / 3.68 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.51 | **3.685** | 5.040 | 0.6416 | 1.295 | 3.77 / 3.58 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.23 | **3.848** | 5.461 | 0.6012 | 1.614 | 3.92 / 3.77 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.14 | **3.959** | 5.318 | 0.4853 | 1.642 | 3.87 / 4.06 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.01 | **4.090** | 5.644 | 0.6542 | 0.805 | 4.19 / 3.99 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.33 | **4.112** | 5.642 | 0.6647 | 1.147 | 4.32 / 3.90 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.27 | **4.198** | 5.612 | 0.6569 | 1.271 | 4.23 / 4.17 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.18 | **4.264** | 6.190 | 0.5645 | 0.854 | 4.18 / 4.35 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.34 | **4.322** | 6.240 | 0.6528 | -0.344 | 4.33 / 4.32 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.27 | **4.345** | 6.256 | 0.6117 | 0.705 | 4.37 / 4.32 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.80 | **4.359** | 6.236 | 0.5129 | 0.436 | 4.23 / 4.49 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.90 | **4.380** | 6.020 | 0.6676 | 2.167 | 4.08 / 4.70 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 960 | 18.91 | 21.63 | **4.390** | 5.946 | 0.5206 | 2.724 | 4.22 / 4.57 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.89 | **4.392** | 6.331 | 0.4276 | -0.747 | 4.47 / 4.31 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.51 | **32.251** | 57.482 | 0.5888 | -20.837 | 30.93 / 33.57 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 31.36 | **23.277** | 44.480 | 0.3986 | -15.715 | 22.63 / 23.93 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.66 | **21.667** | 48.869 | 0.5258 | -11.836 | 21.42 / 21.92 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.28 | **17.867** | 31.514 | 0.6853 | -9.898 | 18.38 / 17.36 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.86 | **16.023** | 26.076 | 0.6649 | -6.726 | 15.36 / 16.72 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.55 | **12.713** | 21.872 | 0.4739 | -8.087 | 12.80 / 12.62 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 23.47 | **12.416** | 14.582 | -9.6856 | 12.128 | 14.29 / 10.52 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.14 | **12.055** | 19.679 | 0.7461 | 2.537 | 12.22 / 11.89 |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 416 | 15.91 | 26.04 | **11.692** | 13.955 | -3.9117 | 10.129 | 11.15 / 12.22 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.68 | **11.644** | 16.318 | 0.4549 | 5.023 | 12.00 / 11.28 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.13 | **11.287** | 22.135 | 0.6533 | -5.129 | 11.17 / 11.41 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 38.98 | **11.117** | 13.328 | -1.4054 | 9.348 | 12.73 / 9.36 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.51 | **10.848** | 19.792 | 0.6554 | 6.450 | 10.16 / 11.55 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 31.57 | **10.620** | 15.952 | 0.4337 | 2.145 | 10.77 / 10.47 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.74 | **10.494** | 15.738 | 0.7040 | -3.292 | 10.54 / 10.45 |

## [v1] `temporal_ir_net` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.819** | Mean Station MAE: **6.830** | Median Station RMSE: **7.952**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 18.48 | **3.386** | 4.745 | 0.6640 | 0.382 | — / 3.39 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.89 | **3.584** | 4.900 | 0.6450 | 1.538 | — / 3.58 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 16.81 | **3.680** | 5.235 | 0.6437 | -1.084 | — / 3.68 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.13 | **3.771** | 5.225 | 0.6356 | 1.649 | — / 3.77 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.13 | **3.904** | 5.332 | 0.7031 | 0.981 | — / 3.90 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 18.86 | **3.994** | 5.494 | 0.6726 | 0.691 | — / 3.99 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.61 | **4.056** | 5.377 | 0.4271 | 2.258 | — / 4.06 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 466 | 16.92 | 18.02 | **4.166** | 5.574 | 0.6622 | 1.096 | — / 4.17 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.10 | **4.189** | 5.596 | 0.7228 | 0.602 | — / 4.19 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.50 | **4.307** | 6.171 | 0.4512 | -0.207 | — / 4.31 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.87 | **4.317** | 6.021 | 0.6824 | 0.055 | — / 4.32 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 23.05 | **4.322** | 6.023 | 0.6366 | 0.610 | — / 4.32 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.64 | **4.338** | 6.169 | 0.6523 | 0.952 | — / 4.34 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.04 | **4.352** | 6.263 | 0.5352 | 0.802 | — / 4.35 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 23.83 | **4.366** | 5.852 | 0.7621 | -0.309 | — / 4.37 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.57 | **33.574** | 58.491 | 0.5737 | -20.888 | — / 33.57 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 31.96 | **23.934** | 45.133 | 0.3892 | -15.925 | — / 23.93 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 37.51 | **21.920** | 50.120 | 0.4999 | -13.652 | — / 21.92 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 42.49 | **17.356** | 30.070 | 0.7135 | -8.640 | — / 17.36 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 43.41 | **16.716** | 28.241 | 0.6099 | -8.711 | — / 16.72 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 25.92 | **12.625** | 21.879 | 0.4724 | -8.613 | — / 12.62 |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 210 | 15.83 | 26.60 | **12.225** | 14.497 | -4.3597 | 10.768 | — / 12.22 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 38.59 | **11.887** | 19.650 | 0.7459 | 1.125 | — / 11.89 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 29.28 | **11.548** | 21.221 | 0.6070 | 6.938 | — / 11.55 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.76 | **11.407** | 21.938 | 0.6725 | -5.056 | — / 11.41 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.19 | **11.282** | 15.856 | 0.4875 | 4.508 | — / 11.28 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.19 | **10.862** | 13.383 | -0.1075 | 8.964 | — / 10.86 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 50.20 | **10.840** | 15.891 | 0.7316 | 7.648 | — / 10.84 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 21.63 | **10.524** | 12.589 | -6.9114 | 10.152 | — / 10.52 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 30.84 | **10.472** | 15.859 | 0.4417 | 1.526 | — / 10.47 |

## [v1] `temporal_ir_net` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.780** | Mean Station MAE: **6.739** | Median Station RMSE: **8.005**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.83 | **3.602** | 4.929 | 0.5577 | 0.325 | 3.75 / 3.45 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.73 | **3.613** | 5.189 | 0.6201 | 1.517 | 3.76 / 3.45 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.06 | **3.701** | 5.135 | 0.6589 | -0.889 | 3.68 / 3.72 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.18 | **3.799** | 5.474 | 0.5992 | 1.561 | 3.84 / 3.76 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.56 | **3.811** | 5.501 | 0.5494 | 1.419 | 3.89 / 3.73 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.97 | **3.938** | 5.501 | 0.7225 | 1.234 | 3.87 / 4.01 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.07 | **4.027** | 4.893 | 0.6036 | 2.107 | 4.07 / 3.99 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.19 | **4.164** | 5.830 | 0.6310 | 0.990 | 4.19 / 4.14 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.70 | **4.182** | 5.769 | 0.6496 | 1.521 | 4.18 / 4.19 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.68 | **4.221** | 5.489 | 0.6256 | 2.248 | 4.19 / 4.25 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.34 | **4.345** | 6.328 | 0.4281 | -1.300 | 4.36 / 4.33 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.23 | **4.362** | 6.469 | 0.4811 | 1.718 | 4.32 / 4.41 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 901 | 24.13 | 23.76 | **4.363** | 6.378 | 0.6734 | -0.364 | 4.42 / 4.30 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.56 | **4.408** | 6.422 | 0.5313 | 1.234 | 4.42 / 4.40 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.66 | **4.413** | 6.342 | 0.6251 | 0.200 | 4.44 / 4.39 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.65 | **32.867** | 59.037 | 0.5662 | -21.702 | 32.25 / 33.49 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 31.28 | **22.969** | 44.269 | 0.4043 | -15.790 | 22.36 / 23.59 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.38 | **20.485** | 46.340 | 0.5736 | -10.112 | 20.14 / 20.84 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 43.03 | **17.987** | 31.302 | 0.6895 | -8.153 | 17.46 / 18.52 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.12 | **15.380** | 24.464 | 0.7050 | -6.468 | 14.82 / 15.96 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.49 | **12.964** | 22.579 | 0.4394 | -8.147 | 12.95 / 12.98 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.48 | **12.221** | 14.348 | -1.7875 | 10.846 | 11.96 / 12.50 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.71 | **12.008** | 20.290 | 0.7301 | 1.104 | 11.83 / 12.19 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.18 | **11.676** | 22.358 | 0.6462 | -5.081 | 11.19 / 12.17 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.55 | **11.512** | 16.105 | 0.4690 | 4.895 | 11.49 / 11.53 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 29.97 | **11.308** | 19.977 | 0.6489 | 7.909 | 10.92 / 11.71 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.71 | **11.134** | 16.246 | 0.6846 | -2.320 | 11.04 / 11.23 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 21.61 | **10.541** | 12.188 | -6.4661 | 10.267 | 10.57 / 10.51 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.50 | **10.439** | 12.690 | -0.8516 | 9.519 | 10.10 / 10.78 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 31.33 | **10.426** | 15.310 | 0.4784 | 1.908 | 10.54 / 10.31 |

## [v1] `tft_lite` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.881** | Mean Station MAE: **6.616** | Median Station RMSE: **7.801**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.91 | **4.087** | 5.714 | 0.5988 | 2.464 | 4.09 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 24.28 | **4.213** | 5.517 | 0.7501 | 0.940 | 4.21 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.48 | **4.248** | 5.639 | 0.5681 | 2.382 | 4.25 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.26 | **4.274** | 5.837 | 0.5614 | 1.251 | 4.27 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 23.55 | **4.291** | 6.055 | 0.6722 | 2.701 | 4.29 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.39 | **4.313** | 5.874 | 0.6750 | 0.676 | 4.31 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.57 | **4.335** | 5.683 | 0.5670 | 2.822 | 4.33 / — |
| `OPENAQ_270250` | Phetbura garden | ภาคกลางและตะวันตก | 487 | 21.63 | 23.77 | **4.344** | 5.509 | 0.8544 | 2.142 | 4.34 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 24.27 | **4.379** | 6.090 | 0.6651 | 1.677 | 4.38 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.55 | **4.426** | 6.207 | 0.4543 | -0.021 | 4.43 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 24.32 | **4.465** | 5.915 | 0.7612 | 0.637 | 4.46 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 25.72 | **4.490** | 5.695 | 0.7742 | 1.601 | 4.49 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 21.36 | **4.496** | 6.277 | 0.6412 | 1.743 | 4.50 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 25.97 | **4.578** | 6.126 | 0.6795 | 0.778 | 4.58 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.92 | **4.598** | 6.001 | 0.6176 | 2.706 | 4.60 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 61.85 | **27.022** | 48.035 | 0.7132 | -15.389 | 27.02 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 34.93 | **19.128** | 37.425 | 0.5682 | -11.344 | 19.13 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 45.92 | **16.296** | 37.158 | 0.7266 | -5.895 | 16.30 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 39.85 | **15.365** | 29.997 | 0.7149 | -11.380 | 15.37 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 49.31 | **14.743** | 20.727 | 0.7194 | 11.570 | 14.74 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.37 | **14.184** | 23.335 | 0.7295 | -5.696 | 14.18 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 31.24 | **13.080** | 22.614 | 0.5465 | 9.448 | 13.08 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.41 | **12.946** | 22.032 | 0.4674 | -8.334 | 12.95 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.70 | **12.503** | 17.208 | 0.3912 | 5.066 | 12.50 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 22.74 | **11.719** | 12.725 | -7.2077 | 11.530 | 11.72 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 27.09 | **11.222** | 19.529 | 0.7190 | -0.628 | 11.22 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 25.29 | **10.592** | 13.340 | -4.0095 | 10.058 | 10.59 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 40.24 | **10.308** | 11.983 | -0.6647 | 10.076 | 10.31 / — |
| `OPENAQ_3047300` | Sports Stadium, Chumphon Province | ภาคใต้ | 464 | 13.62 | 22.89 | **10.279** | 11.587 | -0.8867 | 9.277 | 10.28 / — |
| `OPENAQ_225607` | Environment Agency Section 14, Surat Thani | ภาคใต้ | 277 | 12.02 | 21.12 | **9.577** | 10.855 | -3.9578 | 9.108 | 9.58 / — |

## [v1] `tft_lite` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.027** | Mean Station MAE: **6.905** | Median Station RMSE: **8.043**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.20 | **4.247** | 5.917 | 0.6789 | 2.464 | 4.29 / 4.20 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.98 | **4.274** | 5.631 | 0.7406 | 0.625 | 4.21 / 4.33 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.02 | **4.289** | 5.876 | 0.5533 | 1.074 | 4.27 / 4.30 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.34 | **4.393** | 6.044 | 0.5460 | 2.909 | 4.09 / 4.71 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.60 | **4.472** | 6.258 | 0.4407 | -0.038 | 4.43 / 4.52 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.04 | **4.493** | 5.901 | 0.5086 | 2.828 | 4.25 / 4.78 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.90 | **4.512** | 5.655 | 0.7776 | 1.769 | 4.49 / 4.54 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.67 | **4.599** | 6.063 | 0.7502 | 0.964 | 4.46 / 4.73 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 26.04 | **4.600** | 6.172 | 0.6715 | 0.839 | 4.58 / 4.62 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.67 | **4.612** | 6.211 | 0.6473 | 2.134 | 4.38 / 4.85 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 24.18 | **4.665** | 6.252 | 0.6356 | 1.715 | 4.31 / 5.03 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.39 | **4.719** | 6.959 | 0.7698 | 0.792 | 4.75 / 4.69 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 21.06 | **4.720** | 6.217 | 0.4831 | 3.442 | 4.33 / 5.11 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 20.81 | **4.776** | 6.379 | 0.7748 | 1.709 | 4.72 / 4.83 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.68 | **4.784** | 6.435 | 0.7591 | -0.789 | 4.68 / 4.89 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 59.59 | **29.971** | 53.154 | 0.6484 | -17.762 | 27.02 / 32.92 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 35.28 | **20.354** | 39.137 | 0.5344 | -11.793 | 19.13 / 21.60 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.42 | **17.459** | 39.514 | 0.6900 | -7.069 | 16.30 / 18.64 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.09 | **15.999** | 26.436 | 0.6556 | -7.488 | 14.18 / 17.89 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.97 | **15.750** | 30.319 | 0.7087 | -11.213 | 15.37 / 16.14 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 46.98 | **14.120** | 20.344 | 0.7287 | 9.376 | 14.74 / 13.49 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 24.96 | **13.718** | 14.918 | -10.1840 | 13.613 | 11.72 / 15.73 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.39 | **13.111** | 22.214 | 0.4573 | -8.247 | 12.95 / 13.27 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.53 | **12.417** | 22.197 | 0.5666 | 8.467 | 13.08 / 11.74 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.50 | **12.180** | 13.441 | -2.4227 | 10.759 | 13.14 / 11.17 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.18 | **11.803** | 16.333 | 0.4538 | 4.521 | 12.50 / 11.08 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.61 | **11.629** | 21.633 | 0.6688 | -2.648 | 11.22 / 12.05 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 25.89 | **11.143** | 13.583 | -4.1802 | 10.640 | 10.59 / 11.72 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 951 | 11.77 | 21.52 | **10.184** | 11.503 | -4.7900 | 9.753 | 7.23 / 13.21 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.63 | **10.117** | 11.897 | -0.6274 | 9.657 | 10.31 / 9.92 |

## [v1] `tft_lite` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.248** | Mean Station MAE: **7.190** | Median Station RMSE: **8.150**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.83 | **4.202** | 5.768 | 0.6862 | 2.215 | — / 4.20 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.79 | **4.304** | 5.916 | 0.5450 | 0.894 | — / 4.30 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.69 | **4.335** | 5.743 | 0.7312 | 0.309 | — / 4.33 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.64 | **4.521** | 6.310 | 0.4261 | -0.056 | — / 4.52 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 26.08 | **4.535** | 5.613 | 0.7811 | 1.942 | — / 4.54 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 26.11 | **4.622** | 6.219 | 0.6631 | 0.901 | — / 4.62 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 26.00 | **4.659** | 6.493 | 0.4613 | 1.726 | — / 4.66 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 19.85 | **4.671** | 6.187 | 0.5464 | 2.614 | — / 4.67 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 472 | 21.59 | 22.60 | **4.688** | 7.004 | 0.7667 | 1.010 | — / 4.69 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 18.79 | **4.707** | 6.363 | 0.4907 | 3.364 | — / 4.71 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 25.02 | **4.734** | 6.208 | 0.7392 | 1.293 | — / 4.73 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 19.69 | **4.778** | 6.192 | 0.4332 | 3.346 | — / 4.78 |
| `OPENAQ_225621` | Thon Buri Market Sanam Luang 2 | ภาคกลางและตะวันตก | 488 | 22.00 | 23.75 | **4.805** | 6.536 | 0.7442 | 1.753 | — / 4.80 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.77 | **4.833** | 6.454 | 0.7680 | 1.659 | — / 4.83 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 25.08 | **4.849** | 6.333 | 0.6287 | 2.599 | — / 4.85 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 57.32 | **32.920** | 57.821 | 0.5834 | -20.135 | — / 32.92 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 35.63 | **21.603** | 40.806 | 0.5007 | -12.251 | — / 21.60 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 42.89 | **18.645** | 41.783 | 0.6524 | -8.268 | — / 18.64 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.77 | **17.888** | 29.318 | 0.5796 | -9.354 | — / 17.89 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 40.09 | **16.137** | 30.640 | 0.7025 | -11.045 | — / 16.14 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 27.19 | **15.729** | 16.839 | -13.1532 | 15.709 | — / 15.73 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 44.62 | **13.487** | 19.948 | 0.7381 | 7.151 | — / 13.49 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.37 | **13.273** | 22.394 | 0.4473 | -8.161 | — / 13.27 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 470 | 11.89 | 24.89 | **13.205** | 14.143 | -7.9072 | 13.000 | — / 13.21 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 24.10 | **12.046** | 23.592 | 0.6212 | -4.713 | — / 12.05 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 29.80 | **11.740** | 21.763 | 0.5867 | 7.465 | — / 11.74 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 26.53 | **11.719** | 13.833 | -4.3582 | 11.248 | — / 11.72 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 26.64 | **11.084** | 15.382 | 0.5176 | 3.961 | — / 11.08 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 29.14 | **10.996** | 12.806 | -0.0140 | 9.919 | — / 11.00 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 462 | 10.86 | 21.43 | **10.741** | 11.517 | -6.2410 | 10.567 | — / 10.74 |

## [v1] `tft_lite` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.212** | Mean Station MAE: **6.930** | Median Station RMSE: **8.227**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225586` | Elderly Health Rehabilitation Center | ภาคใต้ | 277 | 12.05 | 14.57 | **4.114** | 4.872 | 0.0287 | 2.521 | 4.08 / 5.05 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.25 | **4.272** | 5.917 | 0.5318 | 2.631 | 4.25 / 4.29 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.98 | **4.297** | 5.877 | 0.5533 | 1.033 | 4.27 / 4.32 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.11 | **4.302** | 6.068 | 0.4742 | -0.522 | 4.32 / 4.29 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 26.00 | **4.320** | 5.737 | 0.7161 | 0.796 | 4.37 / 4.27 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.47 | **4.349** | 5.786 | 0.7015 | 0.783 | 4.35 / 4.35 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 25.25 | **4.431** | 5.912 | 0.7140 | 1.891 | 4.53 / 4.34 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 26.26 | **4.435** | 6.071 | 0.7856 | -0.215 | 4.49 / 4.38 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.57 | **4.558** | 6.165 | 0.7417 | 0.871 | 4.61 / 4.51 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 366 | 13.98 | 16.54 | **4.568** | 6.194 | 0.1454 | 2.559 | 4.55 / 4.67 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 26.22 | **4.569** | 5.718 | 0.7726 | 2.088 | 4.62 / 4.51 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.87 | **4.635** | 6.182 | 0.5250 | 3.437 | 4.60 / 4.67 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 22.13 | **4.635** | 6.181 | 0.7046 | -0.086 | 4.68 / 4.59 |
| `OPENAQ_225578` | White Elephant Park | ภาคใต้ | 241 | 11.94 | 14.36 | **4.693** | 5.816 | 0.0909 | 2.420 | 4.59 / 6.31 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.95 | **4.787** | 6.535 | 0.6097 | 2.419 | 4.82 / 4.75 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 62.31 | **28.529** | 50.634 | 0.6809 | -15.041 | 28.32 / 28.74 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 39.34 | **19.540** | 36.025 | 0.6055 | -7.737 | 19.00 / 20.09 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 46.72 | **18.357** | 38.926 | 0.6992 | -4.774 | 17.87 / 18.85 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.68 | **14.962** | 24.280 | 0.7094 | -5.902 | 14.50 / 15.44 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 48.34 | **14.951** | 21.891 | 0.6859 | 10.732 | 14.84 / 15.07 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 43.95 | **14.816** | 27.154 | 0.7663 | -7.234 | 14.66 / 14.97 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.73 | **14.140** | 24.619 | 0.4668 | 11.669 | 14.04 / 14.24 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.32 | **13.479** | 22.529 | 0.4418 | -7.314 | 13.57 / 13.39 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 41.55 | **13.058** | 20.134 | 0.3256 | 11.976 | 13.38 / 12.72 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.08 | **12.928** | 17.317 | 0.3861 | 7.420 | 12.98 / 12.88 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 24.02 | **12.840** | 13.946 | -8.7744 | 12.677 | 12.93 / 12.75 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 42.10 | **12.240** | 13.975 | -1.2455 | 12.126 | 12.74 / 11.73 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.40 | **11.171** | 22.586 | 0.6390 | -4.859 | 10.82 / 11.53 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 44.33 | **10.845** | 14.788 | 0.6950 | 7.893 | 10.98 / 10.71 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.23 | **10.786** | 12.449 | -1.0987 | 10.596 | 10.71 / 10.87 |

## [v1] `tft_lite` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.774** | Mean Station MAE: **6.567** | Median Station RMSE: **8.013**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 13.70 | **3.567** | 4.556 | 0.1040 | 1.601 | 3.57 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 12.27 | **3.576** | 4.489 | 0.5675 | 1.760 | 3.58 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.11 | **3.656** | 5.271 | 0.6424 | -0.890 | 3.66 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 13.12 | **3.749** | 5.120 | -0.2495 | 2.100 | 3.75 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.28 | **3.761** | 5.609 | 0.5321 | 1.101 | 3.76 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 18.97 | **3.867** | 5.399 | 0.6091 | 1.224 | 3.87 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 18.67 | **3.942** | 5.551 | 0.6653 | 0.429 | 3.94 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.14 | **3.947** | 5.033 | 0.5900 | 2.160 | 3.95 / — |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 484 | 18.93 | 20.95 | **4.035** | 5.502 | 0.6109 | 2.023 | 4.04 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.76 | **4.064** | 5.473 | 0.5933 | 1.660 | 4.06 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.38 | **4.223** | 5.738 | 0.6503 | 1.162 | 4.22 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 17.40 | **4.248** | 5.967 | -0.0022 | 2.173 | 4.25 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.76 | **4.315** | 6.355 | 0.6337 | 0.189 | 4.32 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.38 | **4.325** | 6.098 | 0.6497 | -0.326 | 4.33 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 24.33 | **4.328** | 6.048 | 0.7454 | 0.212 | 4.33 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 55.85 | **29.525** | 54.616 | 0.6292 | -21.386 | 29.52 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 34.18 | **23.054** | 42.165 | 0.4519 | -12.090 | 23.05 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 40.73 | **19.559** | 44.519 | 0.6075 | -11.088 | 19.56 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 38.97 | **17.392** | 31.902 | 0.6775 | -12.261 | 17.39 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.71 | **14.700** | 23.762 | 0.7196 | -7.351 | 14.70 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.34 | **13.376** | 22.938 | 0.4227 | -8.411 | 13.38 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.27 | **13.272** | 18.490 | 0.2971 | 5.635 | 13.27 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 21.00 | **12.156** | 25.530 | 0.5198 | -6.718 | 12.16 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 37.90 | **12.021** | 20.121 | 0.7356 | 0.157 | 12.02 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 22.69 | **11.797** | 13.259 | -7.9117 | 11.475 | 11.80 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 27.69 | **10.568** | 15.897 | 0.4362 | -1.843 | 10.57 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 26.31 | **10.553** | 16.181 | 0.6853 | -3.549 | 10.55 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 35.93 | **10.332** | 11.799 | -0.9368 | 6.112 | 10.33 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.74 | **10.074** | 14.390 | 0.7135 | 4.284 | 10.07 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 27.56 | **10.044** | 18.004 | 0.7125 | 5.769 | 10.04 / — |

## [v1] `tft_lite` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.785** | Mean Station MAE: **6.657** | Median Station RMSE: **7.889**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 13.77 | **3.568** | 4.594 | 0.1285 | 1.478 | 3.57 / 3.58 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.42 | **3.615** | 5.293 | 0.5828 | 1.284 | 3.76 / 3.46 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.45 | **3.673** | 5.213 | 0.6485 | -0.500 | 3.66 / 3.69 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.79 | **3.769** | 5.088 | 0.6348 | 1.574 | 4.06 / 3.43 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.33 | **3.882** | 5.387 | 0.6119 | 1.709 | 3.87 / 3.90 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 13.30 | **3.894** | 4.713 | 0.5432 | 2.784 | 3.58 / 4.25 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.61 | **4.090** | 5.632 | 0.6557 | 1.404 | 3.94 / 4.24 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.61 | **4.103** | 5.761 | 0.6906 | 0.142 | 4.33 / 3.88 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.82 | **4.200** | 5.697 | 0.6582 | 1.641 | 4.22 / 4.18 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.11 | **4.266** | 6.205 | 0.6488 | 0.449 | 4.36 / 4.17 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 24.33 | **4.288** | 5.944 | 0.7543 | 0.196 | 4.33 / 4.25 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.14 | **4.322** | 6.014 | 0.5505 | 1.708 | 4.65 / 3.99 |
| `OPENAQ_368408` | Phra Nakhon Park | ภาคกลางและตะวันตก | 938 | 17.44 | 19.29 | **4.364** | 6.146 | 0.6446 | 1.850 | 4.39 / 4.34 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 22.12 | **4.374** | 6.212 | 0.7016 | -0.095 | 4.61 / 4.14 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.28 | **4.382** | 5.916 | 0.3187 | 2.328 | 4.43 / 4.33 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.28 | **31.118** | 57.234 | 0.5923 | -23.067 | 29.52 / 32.71 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 32.51 | **24.339** | 44.523 | 0.3974 | -14.565 | 23.05 / 25.65 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.61 | **19.677** | 43.875 | 0.6178 | -9.882 | 19.56 / 19.80 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.04 | **17.054** | 30.955 | 0.6964 | -11.145 | 17.39 / 16.71 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 41.90 | **16.311** | 27.045 | 0.6395 | -9.681 | 14.70 / 17.99 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.05 | **12.945** | 22.462 | 0.4452 | -8.592 | 13.38 / 12.52 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.69 | **12.628** | 17.642 | 0.3628 | 5.027 | 13.27 / 11.96 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 36.80 | **12.254** | 20.593 | 0.7220 | -0.801 | 12.02 / 12.49 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 21.94 | **12.113** | 25.277 | 0.5478 | -6.322 | 12.16 / 12.07 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 22.48 | **11.394** | 12.770 | -7.1949 | 11.132 | 11.80 / 10.99 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.52 | **10.741** | 16.636 | 0.6692 | -3.511 | 10.55 / 10.93 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 34.34 | **10.540** | 17.476 | 0.4919 | 4.759 | 9.45 / 11.69 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.50 | **10.529** | 13.031 | -0.5617 | -9.791 | 10.74 / 10.32 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 27.97 | **10.368** | 15.728 | 0.4495 | -1.451 | 10.57 / 10.16 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 36.79 | **10.355** | 11.920 | -0.9240 | 7.157 | 10.33 / 10.38 |

## [v1] `tft_lite` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.801** | Mean Station MAE: **6.757** | Median Station RMSE: **7.826**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.82 | **3.426** | 4.601 | 0.6871 | 1.474 | — / 3.43 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 19.57 | **3.460** | 4.936 | 0.6364 | 1.478 | — / 3.46 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.79 | **3.691** | 5.153 | 0.6547 | -0.104 | — / 3.69 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.83 | **3.877** | 5.396 | 0.7312 | 0.620 | — / 3.88 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.69 | **3.898** | 5.374 | 0.6146 | 2.201 | — / 3.90 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.78 | **3.988** | 5.388 | 0.6349 | 1.350 | — / 3.99 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.43 | **4.024** | 5.644 | 0.7403 | 0.053 | — / 4.02 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.23 | **4.063** | 5.337 | 0.4355 | 1.877 | — / 4.06 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.24 | **4.072** | 5.552 | 0.7272 | 0.749 | — / 4.07 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.98 | **4.104** | 5.767 | 0.5751 | -0.295 | — / 4.10 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.27 | **4.108** | 5.636 | 0.6235 | 1.029 | — / 4.11 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 488 | 22.32 | 22.34 | **4.141** | 5.832 | 0.7398 | 0.013 | — / 4.14 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.01 | **4.172** | 6.007 | 0.6703 | 0.321 | — / 4.17 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.28 | **4.176** | 5.654 | 0.6662 | 2.131 | — / 4.18 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 23.66 | **4.227** | 6.125 | 0.6242 | 1.218 | — / 4.23 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 52.71 | **32.711** | 59.737 | 0.5554 | -24.747 | — / 32.71 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 30.80 | **25.648** | 46.803 | 0.3432 | -17.085 | — / 25.65 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 42.51 | **19.796** | 43.208 | 0.6283 | -8.652 | — / 19.80 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 40.02 | **17.988** | 30.086 | 0.5573 | -12.107 | — / 17.99 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.11 | **16.713** | 29.972 | 0.7153 | -10.021 | — / 16.71 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 25.76 | **12.517** | 21.979 | 0.4676 | -8.773 | — / 12.52 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 35.69 | **12.491** | 21.061 | 0.7081 | -1.772 | — / 12.49 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 22.90 | **12.069** | 25.017 | 0.5741 | -5.916 | — / 12.07 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.09 | **11.965** | 16.726 | 0.4297 | 4.403 | — / 11.96 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 37.12 | **11.690** | 19.604 | 0.3701 | 7.260 | — / 11.69 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 22.27 | **10.987** | 12.257 | -6.4994 | 10.787 | — / 10.99 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 26.74 | **10.930** | 17.081 | 0.6532 | -3.473 | — / 10.93 |
| `OPENAQ_225674` | Municipality Office, Nan | ภาคเหนือ | 427 | 39.45 | 31.65 | **10.676** | 16.071 | 0.7488 | -7.794 | — / 10.68 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 27.91 | **10.472** | 12.817 | -0.0158 | 8.684 | — / 10.47 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 28.02 | **10.409** | 18.737 | 0.6936 | 5.678 | — / 10.41 |

## [v1] `tft_lite` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.792** | Mean Station MAE: **6.697** | Median Station RMSE: **7.848**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.06 | **3.526** | 4.844 | 0.6862 | 1.441 | 3.50 / 3.55 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.12 | **3.613** | 5.064 | 0.6382 | 0.904 | 3.77 / 3.43 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.86 | **3.630** | 5.168 | 0.6022 | 1.727 | 3.64 / 3.62 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.66 | **3.736** | 5.223 | 0.6471 | -1.289 | 3.77 / 3.70 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.23 | **3.818** | 4.860 | 0.6088 | 2.265 | 3.83 / 3.81 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 16.66 | **3.903** | 5.305 | 0.2099 | 1.410 | 3.91 / 3.90 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.55 | **3.903** | 5.469 | 0.4556 | 0.054 | 3.94 / 3.87 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.13 | **3.947** | 5.411 | 0.6822 | 0.929 | 3.89 / 4.01 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.39 | **4.089** | 5.654 | 0.7385 | -0.973 | 4.09 / 4.08 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.25 | **4.198** | 5.993 | 0.5546 | 1.736 | 4.18 / 4.21 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.99 | **4.212** | 6.167 | 0.6523 | 1.456 | 4.20 / 4.22 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.25 | **4.241** | 5.736 | 0.6535 | 2.063 | 4.20 / 4.28 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 24.51 | **4.259** | 5.854 | 0.7617 | 0.379 | 4.18 / 4.34 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 19.18 | **4.311** | 5.652 | 0.6520 | 2.175 | 4.29 / 4.33 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.49 | **4.324** | 5.976 | 0.6724 | 1.753 | 4.17 / 4.49 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.47 | **30.301** | 55.615 | 0.6151 | -21.881 | 29.65 / 30.95 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 31.02 | **22.301** | 42.896 | 0.4407 | -16.056 | 21.96 / 22.64 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.77 | **19.532** | 41.260 | 0.6620 | -6.725 | 19.07 / 20.00 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 44.49 | **16.472** | 28.676 | 0.7394 | -6.691 | 16.53 / 16.42 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 25.40 | **14.336** | 16.758 | -13.1143 | 14.058 | 14.27 / 14.40 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.73 | **14.332** | 23.155 | 0.7358 | -7.849 | 14.00 / 14.68 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 26.03 | **13.898** | 19.408 | -16.0915 | 11.577 | 14.15 / 13.64 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.68 | **13.659** | 20.984 | 0.7114 | 1.070 | 13.34 / 13.99 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.71 | **13.476** | 23.121 | 0.4121 | -6.929 | 13.51 / 13.45 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.01 | **12.478** | 17.399 | 0.3802 | 5.351 | 12.48 / 12.48 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.11 | **12.394** | 21.787 | 0.5824 | 8.054 | 11.86 / 12.94 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 22.46 | **11.770** | 24.978 | 0.5585 | -5.798 | 11.31 / 12.24 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 33.23 | **11.109** | 12.506 | -1.9633 | 7.494 | 11.18 / 11.03 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 37.36 | **10.612** | 12.002 | -0.9506 | 7.734 | 10.27 / 10.99 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.57 | **10.469** | 13.196 | -0.6015 | -9.715 | 10.82 / 10.12 |

## [v2] `ir_hybrid` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.902** | Mean Station MAE: **6.683** | Median Station RMSE: **7.867**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 14.30 | **3.957** | 4.808 | 0.0524 | 2.276 | 3.96 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.64 | **4.040** | 5.376 | 0.6449 | 2.198 | 4.04 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.35 | **4.096** | 5.711 | 0.5802 | 0.348 | 4.10 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.90 | **4.162** | 5.708 | 0.7045 | 0.330 | 4.16 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 19.41 | **4.347** | 6.032 | 0.6025 | 1.999 | 4.35 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.34 | **4.398** | 5.724 | 0.7310 | -0.996 | 4.40 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 18.20 | **4.441** | 5.682 | 0.4549 | 2.562 | 4.44 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 24.70 | **4.503** | 6.096 | 0.7464 | 1.023 | 4.50 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 25.47 | **4.517** | 6.233 | 0.6682 | 0.274 | 4.52 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 24.18 | **4.529** | 6.275 | 0.6291 | 1.472 | 4.53 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 20.97 | **4.537** | 6.417 | 0.6250 | 1.345 | 4.54 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 18.32 | **4.584** | 6.496 | 0.4024 | 0.743 | 4.58 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 24.66 | **4.642** | 6.546 | 0.5788 | 1.969 | 4.64 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 26.31 | **4.656** | 6.608 | 0.4789 | 2.739 | 4.66 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 21.33 | **4.678** | 6.318 | 0.4647 | 3.584 | 4.68 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 59.24 | **34.699** | 60.311 | 0.5478 | -18.000 | 34.70 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 42.25 | **19.251** | 44.271 | 0.6119 | -9.566 | 19.25 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 36.46 | **18.138** | 36.366 | 0.5923 | -9.816 | 18.14 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.43 | **15.443** | 24.236 | 0.7083 | -5.634 | 15.44 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 48.75 | **15.390** | 22.802 | 0.6605 | 11.005 | 15.39 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 44.15 | **14.848** | 27.974 | 0.7520 | -7.079 | 14.85 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.94 | **13.487** | 23.154 | 0.4117 | -8.804 | 13.49 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 31.02 | **13.102** | 24.324 | 0.4753 | 9.230 | 13.10 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.50 | **12.028** | 16.976 | 0.4075 | 4.864 | 12.03 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 23.38 | **11.140** | 23.029 | 0.6093 | -4.341 | 11.14 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.64 | **10.554** | 11.531 | -5.7406 | 10.423 | 10.55 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.45 | **10.437** | 16.795 | 0.5238 | 8.146 | 10.44 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 27.62 | **9.978** | 11.749 | 0.1458 | 8.303 | 9.98 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.60 | **9.658** | 13.578 | 0.7449 | 4.140 | 9.66 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 29.98 | **9.532** | 14.737 | 0.5155 | 0.451 | 9.53 / — |

## [v2] `ir_hybrid` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.978** | Mean Station MAE: **6.794** | Median Station RMSE: **7.944**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.68 | **4.020** | 5.238 | 0.6591 | 2.249 | 4.04 / 4.00 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 14.40 | **4.044** | 4.934 | 0.0710 | 2.170 | 3.96 / 5.76 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.45 | **4.110** | 5.639 | 0.5887 | 0.503 | 4.10 / 4.12 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.84 | **4.200** | 5.367 | 0.4757 | 2.334 | 4.44 / 3.95 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.50 | **4.290** | 5.800 | 0.7000 | 0.809 | 4.16 / 4.42 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.23 | **4.370** | 5.655 | 0.7384 | -1.126 | 4.40 / 4.34 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 18.26 | **4.398** | 6.276 | 0.4375 | 0.623 | 4.58 / 4.21 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.64 | **4.444** | 5.949 | 0.7595 | 0.935 | 4.50 / 4.38 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.55 | **4.457** | 6.234 | 0.5583 | 2.224 | 4.35 / 4.57 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.55 | **4.517** | 6.194 | 0.6691 | 0.353 | 4.52 / 4.52 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.81 | **4.567** | 5.934 | 0.7551 | 1.683 | 4.83 / 4.30 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 21.12 | **4.590** | 6.552 | 0.3606 | 2.982 | 4.90 / 4.26 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 21.21 | **4.611** | 6.175 | 0.5985 | 3.029 | 4.72 / 4.50 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 24.22 | **4.621** | 6.365 | 0.6224 | 1.753 | 4.53 / 4.72 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 19.58 | **4.646** | 6.505 | 0.7658 | 0.473 | 4.68 / 4.61 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.00 | **37.458** | 66.739 | 0.4457 | -22.351 | 34.70 / 40.22 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.29 | **20.473** | 39.592 | 0.5235 | -10.780 | 18.14 / 22.85 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.36 | **20.235** | 47.375 | 0.5544 | -11.128 | 19.25 / 21.24 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.96 | **16.466** | 26.375 | 0.6571 | -6.622 | 15.44 / 17.53 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.12 | **16.325** | 31.793 | 0.6797 | -10.064 | 14.85 / 17.81 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.23 | **14.597** | 22.443 | 0.6698 | 7.622 | 15.39 / 13.79 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.06 | **13.205** | 22.676 | 0.4346 | -8.581 | 13.49 / 12.93 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 29.51 | **12.557** | 22.473 | 0.5557 | 7.450 | 13.10 / 12.00 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.13 | **11.866** | 16.685 | 0.4301 | 4.471 | 12.03 / 11.70 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.03 | **11.671** | 24.239 | 0.5842 | -5.229 | 11.14 / 12.21 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 34.76 | **10.836** | 12.039 | -1.7463 | 9.023 | 10.60 / 11.09 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 21.26 | **10.033** | 11.088 | -5.1792 | 9.916 | 10.55 / 9.51 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 39.57 | **9.977** | 13.889 | 0.7309 | 3.138 | 9.66 / 10.30 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 38.95 | **9.885** | 11.602 | -0.8226 | 9.318 | 8.94 / 10.91 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 30.24 | **9.869** | 22.551 | 0.7245 | -7.381 | 9.11 / 10.63 |

## [v2] `ir_hybrid` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.943** | Mean Station MAE: **6.928** | Median Station RMSE: **7.942**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.46 | **3.951** | 5.021 | 0.5004 | 2.099 | — / 3.95 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.73 | **4.000** | 5.092 | 0.6739 | 2.302 | — / 4.00 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.55 | **4.124** | 5.565 | 0.5973 | 0.659 | — / 4.12 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 18.20 | **4.205** | 6.037 | 0.4748 | 0.498 | — / 4.21 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.60 | **4.260** | 6.065 | 0.4512 | 2.506 | — / 4.26 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.13 | **4.297** | 5.586 | 0.7832 | 0.992 | — / 4.30 |
| `OPENAQ_6326620` | At Nong Lu Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 56 | 19.80 | 19.38 | **4.332** | 5.300 | 0.8377 | -0.416 | — / 4.33 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.12 | **4.341** | 5.585 | 0.7458 | -1.258 | — / 4.34 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.57 | **4.384** | 5.797 | 0.7726 | 0.848 | — / 4.38 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.12 | **4.425** | 5.896 | 0.6954 | 1.311 | — / 4.42 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 21.00 | **4.498** | 6.136 | 0.6069 | 2.851 | — / 4.50 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.64 | **4.517** | 6.154 | 0.6701 | 0.433 | — / 4.52 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 19.69 | **4.567** | 6.432 | 0.5097 | 2.452 | — / 4.57 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 19.68 | **4.610** | 6.407 | 0.7713 | 0.562 | — / 4.61 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 25.41 | **4.639** | 6.354 | 0.6737 | 1.310 | — / 4.64 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 50.76 | **40.218** | 72.600 | 0.3433 | -26.703 | — / 40.22 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 36.12 | **22.851** | 42.628 | 0.4551 | -11.761 | — / 22.85 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.44 | **21.240** | 50.347 | 0.4953 | -12.723 | — / 21.24 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 38.06 | **17.813** | 35.221 | 0.6069 | -13.070 | — / 17.81 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.47 | **17.531** | 28.432 | 0.6046 | -7.651 | — / 17.53 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.66 | **13.794** | 22.074 | 0.6794 | 4.194 | — / 13.79 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.17 | **12.925** | 22.191 | 0.4573 | -8.360 | — / 12.93 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 22.68 | **12.214** | 25.416 | 0.5604 | -6.136 | — / 12.21 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 27.97 | **12.000** | 20.410 | 0.6365 | 5.632 | — / 12.00 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 26.75 | **11.700** | 16.381 | 0.4530 | 4.066 | — / 11.70 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 39.93 | **10.915** | 12.313 | -0.9973 | 10.507 | — / 10.91 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 46.14 | **10.658** | 14.947 | 0.7626 | 3.595 | — / 10.66 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 28.94 | **10.629** | 25.390 | 0.6544 | -8.729 | — / 10.63 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 38.52 | **10.303** | 14.200 | 0.7164 | 2.115 | — / 10.30 |
| `OPENAQ_225674` | Municipality Office, Nan | ภาคเหนือ | 427 | 39.45 | 33.28 | **10.229** | 15.693 | 0.7604 | -6.164 | — / 10.23 |

## [v2] `ir_hybrid` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.995** | Mean Station MAE: **6.814** | Median Station RMSE: **8.088**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.08 | **3.487** | 4.583 | 0.7390 | 1.649 | 3.58 / 3.40 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 13.90 | **3.830** | 4.812 | 0.1161 | 1.677 | 3.77 / 5.05 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.88 | **4.019** | 5.268 | 0.4949 | 1.374 | 4.10 / 3.94 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.85 | **4.154** | 5.671 | 0.5840 | -0.099 | 4.15 / 4.16 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 14.98 | **4.156** | 5.424 | -0.3347 | 0.529 | 4.16 / 4.15 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.57 | **4.281** | 5.809 | 0.6165 | 1.246 | 4.33 / 4.23 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.10 | **4.308** | 6.108 | 0.4672 | -0.535 | 4.36 / 4.25 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.16 | **4.341** | 6.016 | 0.5160 | 2.548 | 4.30 / 4.39 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.64 | **4.365** | 5.916 | 0.6879 | 0.950 | 4.32 / 4.41 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.53 | **4.417** | 5.991 | 0.6304 | 1.944 | 4.53 / 4.30 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.13 | **4.597** | 6.420 | 0.4185 | 2.914 | 4.68 / 4.50 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.89 | **4.603** | 5.893 | 0.7585 | 1.758 | 4.69 / 4.52 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.85 | **4.629** | 6.718 | 0.4348 | 1.482 | 4.65 / 4.61 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.66 | **4.643** | 6.220 | 0.7371 | 0.962 | 4.71 / 4.57 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.60 | **4.652** | 6.028 | 0.7028 | -0.758 | 4.72 / 4.58 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 58.68 | **34.049** | 57.421 | 0.5897 | -18.666 | 33.16 / 34.93 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 35.55 | **21.436** | 41.019 | 0.4885 | -11.520 | 20.83 / 22.05 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.65 | **19.346** | 45.292 | 0.5927 | -10.846 | 19.03 / 19.67 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.64 | **17.053** | 27.854 | 0.6176 | -8.942 | 16.56 / 17.57 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 37.50 | **16.401** | 31.358 | 0.6884 | -13.677 | 15.96 / 16.84 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.88 | **13.473** | 21.320 | 0.7020 | 8.269 | 13.32 / 13.63 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.58 | **13.286** | 22.750 | 0.4309 | -8.061 | 13.38 / 13.20 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.65 | **12.165** | 17.026 | 0.4065 | 4.994 | 12.19 / 12.14 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.78 | **11.772** | 23.320 | 0.6151 | -4.482 | 11.24 / 12.31 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.58 | **11.269** | 17.402 | 0.4961 | 9.001 | 11.46 / 11.07 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 21.48 | **10.969** | 12.256 | -2.0890 | 10.969 | 10.89 / 11.06 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.27 | **10.925** | 12.406 | -1.0841 | 10.637 | 10.80 / 11.06 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.55 | **10.536** | 14.498 | 0.7068 | 5.111 | 10.64 / 10.43 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.63 | **10.382** | 12.265 | -0.7296 | 9.654 | 10.42 / 10.34 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.21 | **10.203** | 12.262 | 0.0699 | 8.940 | 10.12 / 10.29 |

## [v2] `ir_hybrid` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.792** | Mean Station MAE: **6.672** | Median Station RMSE: **7.935**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.39 | **3.702** | 5.292 | 0.5835 | 1.205 | 3.70 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 16.77 | **3.762** | 5.370 | 0.6289 | -1.235 | 3.76 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.14 | **3.819** | 5.281 | 0.6213 | 1.037 | 3.82 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.13 | **3.920** | 5.514 | 0.7282 | 1.273 | 3.92 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.13 | **3.921** | 5.523 | 0.5910 | 1.381 | 3.92 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.12 | **3.930** | 5.452 | 0.4982 | 0.474 | 3.93 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 18.91 | **4.074** | 5.626 | 0.6562 | 0.670 | 4.07 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 14.46 | **4.095** | 5.009 | -0.0828 | 2.369 | 4.09 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.01 | **4.110** | 5.877 | 0.5754 | 0.545 | 4.11 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.91 | **4.110** | 5.780 | 0.6013 | 1.335 | 4.11 / — |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 478 | 17.08 | 18.32 | **4.142** | 5.501 | 0.6697 | 1.240 | 4.14 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.21 | **4.224** | 5.870 | 0.5767 | 1.771 | 4.22 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.44 | **4.241** | 6.122 | 0.5905 | 1.038 | 4.24 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.46 | **4.241** | 5.745 | 0.6495 | 1.250 | 4.24 / — |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 484 | 18.93 | 21.26 | **4.268** | 5.935 | 0.5473 | 2.329 | 4.27 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 52.87 | **34.118** | 60.933 | 0.5385 | -24.365 | 34.12 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 28.50 | **23.125** | 45.413 | 0.3642 | -17.773 | 23.12 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 40.43 | **20.287** | 46.634 | 0.5694 | -11.384 | 20.29 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 39.78 | **18.443** | 33.224 | 0.6502 | -11.445 | 18.44 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 44.11 | **15.732** | 25.869 | 0.6676 | -6.959 | 15.73 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.93 | **12.897** | 22.302 | 0.4543 | -8.820 | 12.90 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 39.19 | **12.349** | 20.392 | 0.7284 | 1.441 | 12.35 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.47 | **11.845** | 16.594 | 0.4339 | 4.835 | 11.85 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 22.71 | **11.839** | 14.011 | -8.9517 | 11.502 | 11.84 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 39.89 | **11.532** | 13.690 | -1.6072 | 10.078 | 11.53 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 21.97 | **11.091** | 23.250 | 0.6018 | -5.750 | 11.09 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 26.87 | **10.414** | 15.808 | 0.6997 | -2.987 | 10.41 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 21.98 | **10.408** | 14.306 | -8.0998 | 7.530 | 10.41 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 30.19 | **10.295** | 15.581 | 0.4584 | 0.660 | 10.29 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 30.64 | **10.195** | 22.761 | 0.7165 | -6.936 | 10.20 / — |

## [v2] `ir_hybrid` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.755** | Mean Station MAE: **6.753** | Median Station RMSE: **7.967**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.45 | **3.613** | 5.049 | 0.6203 | 1.317 | 3.70 / 3.52 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.36 | **3.703** | 5.107 | 0.6320 | 1.143 | 3.82 / 3.57 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.16 | **3.805** | 5.301 | 0.6365 | -0.789 | 3.76 / 3.85 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.52 | **3.953** | 5.381 | 0.4730 | 1.016 | 3.93 / 3.98 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.73 | **3.978** | 5.568 | 0.6148 | 1.292 | 4.22 / 3.73 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.41 | **4.044** | 5.655 | 0.5723 | 1.796 | 3.92 / 4.17 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 14.52 | **4.119** | 5.087 | -0.0684 | 2.228 | 4.09 / 4.48 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.90 | **4.147** | 5.772 | 0.5869 | 1.385 | 4.11 / 4.19 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.07 | **4.160** | 5.726 | 0.6441 | 0.860 | 4.07 / 4.25 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.50 | **4.207** | 5.738 | 0.6980 | 1.760 | 3.92 / 4.51 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.45 | **4.213** | 5.676 | 0.6608 | 1.267 | 4.24 / 4.18 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.96 | **4.302** | 6.155 | 0.6545 | 0.301 | 4.31 / 4.29 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.71 | **4.316** | 6.160 | 0.5247 | 0.340 | 4.11 / 4.53 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.34 | **4.329** | 6.188 | 0.6586 | -0.348 | 4.29 / 4.37 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.44 | **4.339** | 5.739 | 0.6413 | 1.437 | 4.14 / 4.54 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.47 | **35.081** | 62.485 | 0.5141 | -24.874 | 34.12 / 36.05 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 29.71 | **23.724** | 45.954 | 0.3581 | -17.357 | 23.12 / 24.33 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.77 | **20.507** | 46.821 | 0.5648 | -11.724 | 20.29 / 20.73 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.51 | **18.462** | 32.829 | 0.6585 | -10.674 | 18.44 / 18.48 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.25 | **16.587** | 27.587 | 0.6249 | -7.336 | 15.73 / 17.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.10 | **12.821** | 22.264 | 0.4549 | -8.535 | 12.90 / 12.75 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 37.73 | **12.053** | 20.163 | 0.7335 | 0.126 | 12.35 / 11.75 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.29 | **11.783** | 16.549 | 0.4393 | 4.634 | 11.85 / 11.72 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 22.44 | **11.566** | 23.498 | 0.6092 | -5.818 | 11.09 / 12.05 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 22.58 | **11.560** | 13.780 | -8.5436 | 11.234 | 11.84 / 11.28 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 38.63 | **10.772** | 12.675 | -1.1755 | 9.000 | 11.53 / 9.95 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.28 | **10.629** | 16.381 | 0.6793 | -3.756 | 10.41 / 10.85 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.39 | **10.569** | 13.409 | -0.6535 | -9.903 | 11.42 / 9.72 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 29.91 | **10.397** | 15.529 | 0.4634 | 0.493 | 10.29 / 10.50 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.36 | **10.366** | 18.759 | 0.6904 | 5.304 | 9.44 / 11.31 |

## [v2] `ir_hybrid` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.862** | Mean Station MAE: **6.855** | Median Station RMSE: **8.000**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 19.53 | **3.520** | 4.779 | 0.6593 | 1.435 | — / 3.52 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.61 | **3.569** | 4.898 | 0.6454 | 1.266 | — / 3.57 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.23 | **3.727** | 5.241 | 0.6545 | 0.802 | — / 3.73 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.56 | **3.848** | 5.231 | 0.6443 | -0.336 | — / 3.85 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.93 | **3.977** | 5.306 | 0.4422 | 1.575 | — / 3.98 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.70 | **4.169** | 5.785 | 0.5533 | 2.217 | — / 4.17 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.43 | **4.184** | 5.604 | 0.6721 | 1.284 | — / 4.18 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.89 | **4.186** | 5.763 | 0.5704 | 1.438 | — / 4.19 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.11 | **4.245** | 6.026 | 0.6638 | 0.630 | — / 4.25 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.22 | **4.247** | 5.824 | 0.6320 | 1.051 | — / 4.25 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.07 | **4.291** | 6.058 | 0.6648 | 0.379 | — / 4.29 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 24.05 | **4.372** | 6.123 | 0.6715 | 0.235 | — / 4.37 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.54 | **4.423** | 6.143 | 0.6516 | 0.332 | — / 4.42 |
| `OPENAQ_368408` | Phra Nakhon Park | ภาคกลางและตะวันตก | 465 | 17.36 | 19.55 | **4.431** | 6.229 | 0.6338 | 2.190 | — / 4.43 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.60 | **4.461** | 6.392 | 0.4111 | -0.098 | — / 4.46 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 52.08 | **36.045** | 64.000 | 0.4897 | -25.383 | — / 36.05 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 30.95 | **24.333** | 46.499 | 0.3517 | -16.933 | — / 24.33 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.09 | **20.732** | 47.011 | 0.5600 | -12.072 | — / 20.73 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.23 | **18.481** | 32.427 | 0.6668 | -9.898 | — / 18.48 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.39 | **17.478** | 29.269 | 0.5810 | -7.728 | — / 17.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.28 | **12.746** | 22.227 | 0.4555 | -8.252 | — / 12.75 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 22.93 | **12.051** | 23.750 | 0.6162 | -5.888 | — / 12.05 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 36.26 | **11.752** | 19.928 | 0.7387 | -1.208 | — / 11.75 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.11 | **11.719** | 16.502 | 0.4449 | 4.427 | — / 11.72 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 28.32 | **11.310** | 20.162 | 0.6453 | 5.977 | — / 11.31 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 22.44 | **11.280** | 13.544 | -8.1564 | 10.964 | — / 11.28 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 25.68 | **10.845** | 16.938 | 0.6590 | -4.529 | — / 10.85 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 29.64 | **10.501** | 15.477 | 0.4684 | 0.325 | — / 10.50 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 40.03 | **10.157** | 13.806 | 0.7319 | 3.620 | — / 10.16 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 32.06 | **10.125** | 22.126 | 0.7375 | -5.617 | — / 10.12 |

## [v2] `ir_hybrid` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.869** | Mean Station MAE: **6.681** | Median Station RMSE: **8.105**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 17.89 | **3.381** | 4.883 | 0.6449 | -0.244 | 3.48 / 3.27 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.13 | **3.466** | 4.860 | 0.6668 | 0.919 | 3.62 / 3.29 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.68 | **3.670** | 5.166 | 0.5143 | 0.175 | 3.83 / 3.51 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.48 | **3.741** | 5.246 | 0.6440 | -0.473 | 3.68 / 3.80 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.71 | **3.805** | 5.280 | 0.6536 | 1.272 | 3.75 / 3.86 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.11 | **3.872** | 5.600 | 0.5806 | 1.492 | 3.84 / 3.90 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.19 | **4.181** | 5.892 | 0.6232 | 0.983 | 4.18 / 4.18 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.38 | **4.186** | 5.866 | 0.6844 | 1.640 | 4.10 / 4.28 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.42 | **4.196** | 5.147 | 0.5613 | 2.448 | 4.21 / 4.18 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.41 | **4.210** | 5.810 | 0.6445 | 1.223 | 4.23 / 4.19 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.17 | **4.234** | 6.166 | 0.5237 | 0.803 | 4.23 / 4.24 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.21 | **4.237** | 6.146 | 0.5707 | 0.884 | 4.22 / 4.25 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 14.65 | **4.317** | 5.824 | -0.4007 | 2.355 | 4.33 / 4.09 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.89 | **4.374** | 6.203 | 0.6413 | 0.428 | 4.39 / 4.36 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 13.91 | **4.416** | 5.936 | -0.3452 | 1.681 | 4.37 / 5.43 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 50.04 | **34.554** | 62.680 | 0.5111 | -27.308 | 33.79 / 35.32 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 29.68 | **23.439** | 45.037 | 0.3834 | -17.392 | 22.80 / 24.09 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.84 | **20.994** | 47.108 | 0.5594 | -11.652 | 20.89 / 21.10 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.83 | **17.835** | 31.020 | 0.6951 | -10.350 | 17.39 / 18.28 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.92 | **15.605** | 25.260 | 0.6855 | -7.665 | 15.27 / 15.96 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 25.73 | **12.829** | 22.291 | 0.4536 | -8.904 | 12.81 / 12.85 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 20.88 | **11.958** | 24.587 | 0.5722 | -7.381 | 11.64 / 12.29 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.32 | **11.845** | 14.208 | -1.7335 | 9.694 | 11.48 / 12.24 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.53 | **11.484** | 19.359 | 0.7543 | 0.929 | 11.52 / 11.45 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.98 | **11.069** | 15.657 | 0.4981 | 4.322 | 10.95 / 11.19 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 11.93 | **10.829** | 13.585 | -0.6971 | -10.355 | 11.27 / 10.39 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 25.17 | **10.759** | 16.486 | 0.6752 | -4.867 | 10.80 / 10.72 |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 416 | 15.91 | 24.57 | **10.540** | 12.930 | -3.2171 | 8.663 | 10.32 / 10.76 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 21.38 | **10.412** | 12.393 | -6.7183 | 10.032 | 10.43 / 10.39 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.18 | **10.300** | 18.861 | 0.6871 | 5.121 | 10.04 / 10.57 |

## [v2] `ir_pinball` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.833** | Mean Station MAE: **6.592** | Median Station RMSE: **7.760**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.67 | **3.785** | 4.626 | 0.0487 | 1.226 | 3.79 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 14.14 | **3.893** | 4.755 | 0.0732 | 2.112 | 3.89 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.02 | **4.041** | 5.640 | 0.5906 | 0.011 | 4.04 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.26 | **4.074** | 5.544 | 0.6224 | 1.816 | 4.07 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.17 | **4.106** | 5.600 | 0.4705 | 1.528 | 4.11 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.89 | **4.114** | 5.787 | 0.6341 | 1.489 | 4.11 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.73 | **4.198** | 5.731 | 0.7020 | 0.160 | 4.20 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 21.21 | **4.237** | 5.649 | 0.6715 | 1.630 | 4.24 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.52 | **4.378** | 5.673 | 0.7358 | -0.818 | 4.38 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.53 | **4.415** | 6.317 | 0.4348 | -0.046 | 4.42 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.60 | **4.449** | 6.557 | 0.3606 | 2.418 | 4.45 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.93 | **4.449** | 6.399 | 0.5114 | 2.353 | 4.45 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.69 | **4.461** | 5.949 | 0.6242 | 2.479 | 4.46 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 24.12 | **4.482** | 5.986 | 0.7555 | 0.439 | 4.48 / — |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 484 | 21.61 | 22.07 | **4.482** | 6.618 | 0.7919 | 0.459 | 4.48 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 54.35 | **34.032** | 60.337 | 0.5474 | -22.889 | 34.03 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 39.15 | **19.423** | 45.420 | 0.5915 | -12.661 | 19.42 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 34.79 | **19.066** | 38.348 | 0.5467 | -11.483 | 19.07 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.15 | **16.167** | 26.232 | 0.6582 | -7.913 | 16.17 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 38.46 | **16.144** | 31.850 | 0.6785 | -12.772 | 16.14 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.80 | **13.295** | 23.146 | 0.4121 | -8.941 | 13.29 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.77 | **11.709** | 19.418 | 0.7538 | 4.023 | 11.71 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 26.68 | **11.287** | 16.060 | 0.4697 | 4.040 | 11.29 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 22.65 | **10.948** | 22.503 | 0.6269 | -5.070 | 10.95 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 28.58 | **10.601** | 19.703 | 0.6557 | 6.793 | 10.60 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 28.61 | **10.229** | 21.136 | 0.7555 | -8.966 | 10.23 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.04 | **9.978** | 10.711 | -4.8155 | 9.828 | 9.98 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 31.33 | **9.898** | 12.586 | 0.0783 | -5.400 | 9.90 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 26.39 | **9.698** | 15.419 | 0.7142 | -3.470 | 9.70 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 27.33 | **9.578** | 11.705 | 0.1522 | 8.019 | 9.58 / — |

## [v2] `ir_pinball` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.989** | Mean Station MAE: **6.761** | Median Station RMSE: **7.908**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 14.19 | **3.936** | 4.845 | 0.1041 | 1.966 | 3.89 / 4.77 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.43 | **4.079** | 5.450 | 0.6309 | 1.999 | 4.07 / 4.08 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.34 | **4.095** | 5.034 | -0.1499 | 1.881 | 3.79 / 4.41 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.34 | **4.163** | 5.617 | 0.4257 | 1.840 | 4.11 / 4.22 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.30 | **4.234** | 5.898 | 0.5500 | 0.352 | 4.04 / 4.43 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.39 | **4.308** | 6.226 | 0.4464 | -0.244 | 4.42 / 4.20 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.46 | **4.415** | 6.008 | 0.6781 | 0.776 | 4.20 / 4.64 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.72 | **4.487** | 5.919 | 0.6392 | 2.135 | 4.24 / 4.74 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 19.37 | **4.493** | 6.149 | 0.7907 | 0.265 | 4.55 / 4.43 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.27 | **4.504** | 5.845 | 0.7205 | -1.086 | 4.38 / 4.63 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.29 | **4.505** | 6.201 | 0.5629 | 1.966 | 4.11 / 4.90 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.48 | **4.573** | 6.062 | 0.7503 | 0.780 | 4.48 / 4.66 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.89 | **4.650** | 6.202 | 0.5949 | 2.705 | 4.46 / 4.84 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 26.11 | **4.666** | 5.972 | 0.7519 | 1.975 | 4.84 / 4.49 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.81 | **4.690** | 6.924 | 0.7722 | 1.216 | 4.48 / 4.90 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.61 | **34.674** | 60.423 | 0.5456 | -21.735 | 34.03 / 35.32 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 34.63 | **19.930** | 39.386 | 0.5284 | -12.440 | 19.07 / 20.81 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.32 | **19.242** | 44.677 | 0.6037 | -12.176 | 19.42 / 19.06 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.68 | **16.486** | 26.682 | 0.6491 | -8.901 | 16.17 / 16.82 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 38.36 | **16.352** | 32.294 | 0.6695 | -12.822 | 16.14 / 16.56 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.12 | **13.220** | 22.738 | 0.4315 | -8.516 | 13.29 / 13.15 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 44.15 | **12.600** | 20.008 | 0.7376 | 6.543 | 11.71 / 13.50 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.12 | **11.493** | 21.053 | 0.6101 | 8.064 | 10.60 / 12.40 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 22.86 | **11.468** | 23.347 | 0.6143 | -5.396 | 10.95 / 12.00 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.01 | **11.099** | 12.331 | -1.8810 | 10.275 | 11.55 / 10.62 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.23 | **11.074** | 15.863 | 0.4848 | 3.569 | 11.29 / 10.85 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.05 | **10.850** | 12.478 | -1.1084 | 10.421 | 9.34 / 12.49 |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 502 | 36.54 | 32.27 | **10.296** | 12.703 | 0.0418 | -4.274 | 9.90 / 10.70 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.64 | **9.935** | 12.719 | -0.4877 | -9.645 | 10.67 / 9.20 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 25.77 | **9.760** | 15.880 | 0.6986 | -4.266 | 9.70 / 9.82 |

## [v2] `ir_pinball` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.084** | Mean Station MAE: **6.931** | Median Station RMSE: **8.169**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.61 | **4.085** | 5.351 | 0.6398 | 2.186 | — / 4.08 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.25 | **4.196** | 6.129 | 0.4586 | -0.450 | — / 4.20 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.52 | **4.221** | 5.634 | 0.3710 | 2.163 | — / 4.22 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.00 | **4.406** | 5.412 | -0.3567 | 2.536 | — / 4.41 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.59 | **4.428** | 6.150 | 0.5083 | 0.698 | — / 4.43 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 18.93 | **4.430** | 6.061 | 0.7954 | -0.189 | — / 4.43 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.79 | **4.485** | 5.730 | 0.7719 | 1.647 | — / 4.49 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.02 | **4.632** | 6.014 | 0.7052 | -1.355 | — / 4.63 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.23 | **4.642** | 6.286 | 0.6538 | 1.421 | — / 4.64 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.85 | **4.664** | 6.137 | 0.7451 | 1.124 | — / 4.66 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 22.24 | **4.743** | 6.182 | 0.6062 | 2.651 | — / 4.74 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.87 | **4.831** | 6.563 | 0.6013 | 2.390 | — / 4.83 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 21.08 | **4.843** | 6.450 | 0.5656 | 2.935 | — / 4.84 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.39 | **4.854** | 6.550 | 0.6262 | 0.185 | — / 4.85 |
| `OPENAQ_225689` | Phutthamonthon 1 - Borommaratchachonnani Intersection | ภาคกลางและตะวันตก | 487 | 21.98 | 24.40 | **4.867** | 6.695 | 0.6758 | 2.421 | — / 4.87 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.88 | **35.316** | 60.508 | 0.5438 | -20.581 | — / 35.32 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 34.47 | **20.811** | 40.416 | 0.5102 | -13.415 | — / 20.81 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.48 | **19.058** | 43.905 | 0.6162 | -11.680 | — / 19.06 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.19 | **16.818** | 27.144 | 0.6396 | -9.931 | — / 16.82 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 38.26 | **16.561** | 32.734 | 0.6604 | -12.873 | — / 16.56 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 46.56 | **13.502** | 20.589 | 0.7211 | 9.098 | — / 13.50 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.44 | **13.146** | 22.326 | 0.4507 | -8.095 | — / 13.15 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 41.78 | **12.489** | 13.742 | -1.4877 | 12.351 | — / 12.49 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 31.70 | **12.404** | 22.347 | 0.5642 | 9.362 | — / 12.40 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.08 | **12.000** | 24.180 | 0.6022 | -5.729 | — / 12.00 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 25.77 | **10.854** | 15.658 | 0.5002 | 3.084 | — / 10.85 |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 249 | 36.35 | 33.22 | **10.700** | 12.820 | 0.0026 | -3.129 | — / 10.70 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 40.22 | **10.032** | 13.828 | 0.7311 | 3.812 | — / 10.03 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 23.60 | **9.953** | 40.933 | 0.0156 | -0.949 | — / 9.95 |
| `OPENAQ_225652` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 128 | 29.08 | 35.90 | **9.869** | 12.364 | -0.3588 | 6.822 | — / 9.87 |

## [v2] `ir_pinball` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.938** | Mean Station MAE: **6.806** | Median Station RMSE: **7.946**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.45 | **3.510** | 4.637 | 0.7328 | 1.011 | 3.58 / 3.44 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.39 | **4.082** | 5.666 | 0.5848 | 0.446 | 4.00 / 4.16 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 14.79 | **4.178** | 5.056 | 0.0243 | 2.559 | 4.13 / 5.16 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.40 | **4.315** | 5.911 | 0.6884 | 0.717 | 4.24 / 4.39 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.68 | **4.319** | 5.879 | 0.6440 | 2.095 | 4.42 / 4.21 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.89 | **4.328** | 5.685 | 0.7356 | -0.467 | 4.39 / 4.26 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.43 | **4.344** | 6.105 | 0.5016 | 2.809 | 4.33 / 4.36 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.28 | **4.384** | 6.124 | 0.7819 | -1.192 | 4.40 / 4.37 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.21 | **4.392** | 6.010 | 0.5895 | 1.891 | 4.42 / 4.36 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.76 | **4.430** | 6.209 | 0.4560 | 2.544 | 4.50 / 4.35 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.38 | **4.462** | 6.005 | 0.7549 | 0.681 | 4.50 / 4.42 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.68 | **4.531** | 6.602 | 0.4541 | 1.309 | 4.52 / 4.54 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 26.15 | **4.571** | 5.920 | 0.7562 | 2.023 | 4.65 / 4.48 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.74 | **4.602** | 6.392 | 0.6274 | 1.083 | 4.57 / 4.63 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 21.01 | **4.632** | 6.339 | 0.5768 | 2.833 | 4.63 / 4.63 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.56 | **36.086** | 62.398 | 0.5154 | -24.784 | 35.77 / 36.41 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.21 | **20.797** | 39.079 | 0.5358 | -9.862 | 20.37 / 21.23 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 42.76 | **19.771** | 43.224 | 0.6291 | -8.729 | 19.48 / 20.07 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 36.41 | **17.420** | 33.073 | 0.6534 | -14.766 | 17.07 / 17.77 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.32 | **15.670** | 25.965 | 0.6677 | -7.265 | 15.20 / 16.16 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.89 | **13.802** | 23.632 | 0.3859 | -7.750 | 13.84 / 13.77 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 44.34 | **12.364** | 19.905 | 0.7403 | 6.732 | 12.22 / 12.51 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.08 | **11.966** | 16.654 | 0.4322 | 5.418 | 11.89 / 12.05 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 22.97 | **11.902** | 23.729 | 0.6015 | -5.285 | 11.46 / 12.36 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.80 | **11.814** | 18.622 | 0.4230 | 9.225 | 12.06 / 11.55 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.16 | **11.359** | 21.047 | 0.6103 | 8.101 | 11.21 / 11.51 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.12 | **10.812** | 12.479 | -1.1086 | 10.491 | 10.72 / 10.92 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.64 | **10.696** | 11.988 | -1.7230 | 9.905 | 10.61 / 10.79 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.27 | **10.636** | 14.742 | 0.6969 | 4.835 | 10.70 / 10.57 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 25.50 | **10.101** | 16.026 | 0.6931 | -4.529 | 10.15 / 10.05 |

## [v2] `ir_pinball` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.754** | Mean Station MAE: **6.656** | Median Station RMSE: **8.005**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 13.55 | **3.611** | 5.189 | -0.1619 | 1.457 | 3.61 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.36 | **3.653** | 5.361 | 0.5727 | 1.176 | 3.65 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 16.45 | **3.701** | 5.330 | 0.6343 | -1.555 | 3.70 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 12.62 | **3.763** | 5.157 | -0.2677 | 1.601 | 3.76 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.08 | **3.772** | 5.232 | 0.6283 | 0.984 | 3.77 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 15.95 | **3.778** | 5.227 | 0.5388 | 0.310 | 3.78 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 18.98 | **3.899** | 5.482 | 0.5971 | 1.228 | 3.90 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 21.81 | **4.048** | 5.764 | 0.7029 | 0.955 | 4.05 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 18.75 | **4.072** | 5.683 | 0.6491 | 0.508 | 4.07 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.02 | **4.095** | 5.659 | 0.6600 | 0.811 | 4.09 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.86 | **4.107** | 5.828 | 0.5827 | 1.415 | 4.11 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 23.91 | **4.133** | 5.887 | 0.5865 | 0.335 | 4.13 / — |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 478 | 17.08 | 18.38 | **4.154** | 5.525 | 0.6669 | 1.297 | 4.15 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 19.55 | **4.168** | 5.846 | 0.6482 | -0.038 | 4.17 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 13.62 | **4.220** | 6.144 | -0.5474 | 1.594 | 4.22 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.16 | **30.692** | 54.640 | 0.6289 | -19.076 | 30.69 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 30.75 | **21.591** | 42.890 | 0.4329 | -15.519 | 21.59 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 39.51 | **20.664** | 47.796 | 0.5476 | -12.306 | 20.66 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.90 | **18.226** | 32.004 | 0.6754 | -10.327 | 18.23 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 44.22 | **15.621** | 25.928 | 0.6661 | -6.849 | 15.62 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.49 | **12.549** | 21.908 | 0.4733 | -8.257 | 12.55 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 40.26 | **12.024** | 19.702 | 0.7465 | 2.519 | 12.02 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 22.57 | **11.632** | 13.637 | -8.4268 | 11.355 | 11.63 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 21.95 | **11.410** | 23.827 | 0.5817 | -5.766 | 11.41 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 26.96 | **11.393** | 16.161 | 0.4630 | 4.325 | 11.39 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 38.93 | **11.061** | 13.245 | -1.4404 | 9.111 | 11.06 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 22.14 | **10.890** | 14.926 | -8.9057 | 7.696 | 10.89 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 30.29 | **10.744** | 15.962 | 0.4315 | 0.762 | 10.74 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 27.76 | **10.614** | 19.271 | 0.6707 | 5.967 | 10.61 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 24.53 | **10.491** | 14.306 | -4.7609 | 9.298 | 10.49 / — |

## [v2] `ir_pinball` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.752** | Mean Station MAE: **6.699** | Median Station RMSE: **7.950**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 13.65 | **3.657** | 5.236 | -0.1320 | 1.361 | 3.61 / 4.37 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.58 | **3.673** | 5.061 | 0.6386 | 1.365 | 3.77 / 3.56 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.00 | **3.773** | 5.301 | 0.6365 | -0.947 | 3.70 / 3.85 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.90 | **3.790** | 5.322 | 0.5781 | 1.763 | 3.65 / 3.93 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.25 | **3.936** | 5.484 | 0.5977 | 1.633 | 3.90 / 3.97 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.78 | **3.976** | 5.301 | 0.4886 | 1.279 | 3.78 / 4.18 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.20 | **4.097** | 5.651 | 0.6534 | 1.000 | 4.07 / 4.12 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.50 | **4.121** | 5.578 | 0.6724 | 1.313 | 4.09 / 4.15 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.97 | **4.145** | 5.794 | 0.5828 | 1.535 | 4.11 / 4.18 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.64 | **4.254** | 5.636 | 0.6539 | 1.637 | 4.15 / 4.36 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.78 | **4.267** | 5.946 | 0.5616 | 1.263 | 4.13 / 4.41 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 13.63 | **4.269** | 6.193 | -0.4638 | 1.401 | 4.22 / 5.23 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.39 | **4.328** | 6.267 | 0.5536 | 1.062 | 4.40 / 4.26 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.84 | **4.330** | 6.220 | 0.5155 | 0.476 | 4.24 / 4.43 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.93 | **4.337** | 6.347 | 0.4247 | -0.704 | 4.46 / 4.21 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.30 | **32.164** | 58.383 | 0.5758 | -22.049 | 30.69 / 33.64 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 31.20 | **22.373** | 43.735 | 0.4186 | -15.868 | 21.59 / 23.17 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.48 | **20.408** | 46.871 | 0.5638 | -12.014 | 20.66 / 20.15 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.96 | **17.512** | 30.607 | 0.7031 | -9.222 | 18.23 / 16.79 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.30 | **15.905** | 26.314 | 0.6587 | -7.287 | 15.62 / 16.20 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.07 | **12.662** | 22.147 | 0.4606 | -8.568 | 12.55 / 12.78 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.66 | **12.149** | 19.736 | 0.7447 | 3.053 | 12.02 / 12.28 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 22.16 | **11.573** | 23.525 | 0.6084 | -6.095 | 11.41 / 11.74 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 22.34 | **11.319** | 13.429 | -8.0628 | 10.999 | 11.63 / 11.00 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.80 | **11.267** | 15.918 | 0.4812 | 4.140 | 11.39 / 11.14 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.31 | **11.104** | 20.332 | 0.6363 | 6.246 | 10.61 / 11.60 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 38.51 | **10.725** | 12.602 | -1.1504 | 8.883 | 11.06 / 10.36 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 21.85 | **10.569** | 14.519 | -8.5658 | 7.393 | 10.89 / 10.25 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.30 | **10.529** | 13.221 | -0.6075 | -9.991 | 11.38 / 9.67 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 29.41 | **10.460** | 15.622 | 0.4570 | -0.016 | 10.74 / 10.17 |

## [v2] `ir_pinball` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.906** | Mean Station MAE: **6.775** | Median Station RMSE: **7.977**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 18.15 | **3.557** | 4.856 | 0.6514 | 1.807 | — / 3.56 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.56 | **3.847** | 5.272 | 0.6387 | -0.331 | — / 3.85 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.48 | **3.934** | 5.281 | 0.5839 | 2.384 | — / 3.93 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.53 | **3.974** | 5.487 | 0.5982 | 2.045 | — / 3.97 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.66 | **4.123** | 5.618 | 0.6576 | 1.492 | — / 4.12 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.98 | **4.147** | 5.494 | 0.6848 | 1.826 | — / 4.15 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.63 | **4.180** | 5.375 | 0.4274 | 2.278 | — / 4.18 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.09 | **4.184** | 5.759 | 0.5829 | 1.658 | — / 4.18 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.40 | **4.212** | 6.113 | 0.4614 | -0.301 | — / 4.21 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.22 | **4.258** | 6.075 | 0.5626 | 0.980 | — / 4.26 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 24.46 | **4.321** | 6.016 | 0.6828 | 0.646 | — / 4.32 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 23.34 | **4.322** | 6.161 | 0.7431 | -0.385 | — / 4.32 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.42 | **4.323** | 5.804 | 0.7018 | 0.924 | — / 4.32 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 466 | 16.92 | 18.91 | **4.356** | 5.749 | 0.6407 | 1.986 | — / 4.36 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.21 | **4.365** | 6.112 | 0.6552 | 1.001 | — / 4.37 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 52.44 | **33.636** | 61.900 | 0.5226 | -25.022 | — / 33.64 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 31.66 | **23.171** | 44.580 | 0.4041 | -16.223 | — / 23.17 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.45 | **20.147** | 45.907 | 0.5804 | -11.716 | — / 20.15 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 43.02 | **16.792** | 29.133 | 0.7310 | -8.109 | — / 16.79 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.38 | **16.202** | 26.711 | 0.6510 | -7.744 | — / 16.20 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 25.65 | **12.775** | 22.382 | 0.4479 | -8.876 | — / 12.78 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.06 | **12.276** | 19.771 | 0.7428 | 3.594 | — / 12.28 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 22.38 | **11.739** | 23.211 | 0.6334 | -6.432 | — / 11.74 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 28.87 | **11.604** | 21.362 | 0.6018 | 6.531 | — / 11.60 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 26.63 | **11.136** | 15.665 | 0.4998 | 3.949 | — / 11.14 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 22.12 | **11.004** | 13.216 | -7.7183 | 10.641 | — / 11.00 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 25.22 | **10.684** | 16.510 | 0.6760 | -4.993 | — / 10.68 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 38.06 | **10.358** | 11.861 | -0.8535 | 8.635 | — / 10.36 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 21.55 | **10.249** | 14.101 | -8.2117 | 7.090 | — / 10.25 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 28.51 | **10.173** | 15.270 | 0.4825 | -0.802 | — / 10.17 |

## [v2] `ir_pinball` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.857** | Mean Station MAE: **6.746** | Median Station RMSE: **8.058**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.34 | **3.628** | 5.185 | 0.6523 | -0.604 | 3.59 / 3.67 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.70 | **3.629** | 5.067 | 0.6378 | 1.483 | 3.82 / 3.41 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.02 | **3.652** | 5.062 | 0.5335 | 0.513 | 3.78 / 3.52 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.48 | **3.725** | 5.218 | 0.6617 | 1.045 | 3.70 / 3.75 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.98 | **3.814** | 5.583 | 0.5832 | 1.357 | 3.87 / 3.76 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.34 | **3.982** | 5.708 | 0.5147 | 2.206 | 4.05 / 3.91 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.96 | **4.095** | 5.704 | 0.7016 | 1.222 | 4.05 / 4.15 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 14.06 | **4.245** | 5.518 | -0.1624 | 1.833 | 4.20 / 5.11 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.19 | **4.305** | 6.181 | 0.5658 | 0.865 | 4.26 / 4.35 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.59 | **4.338** | 6.000 | 0.6092 | 1.388 | 4.34 / 4.33 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.69 | **4.342** | 6.212 | 0.6403 | 0.229 | 4.40 / 4.28 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.90 | **4.371** | 6.033 | 0.6167 | 1.721 | 4.36 / 4.39 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 15.80 | **4.387** | 6.441 | 0.4075 | -1.833 | 4.40 / 4.37 |
| `OPENAQ_270250` | Phetbura garden | ภาคกลางและตะวันตก | 964 | 21.57 | 23.29 | **4.393** | 5.856 | 0.8347 | 1.719 | 4.42 / 4.37 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.80 | **4.459** | 6.523 | 0.6206 | 0.116 | 4.43 / 4.49 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.29 | **34.066** | 61.188 | 0.5341 | -25.059 | 33.77 / 34.36 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 30.61 | **22.448** | 43.517 | 0.4243 | -16.457 | 21.86 / 23.04 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.87 | **20.300** | 46.231 | 0.5756 | -10.626 | 20.03 / 20.58 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.55 | **18.149** | 31.149 | 0.6925 | -8.630 | 17.75 / 18.55 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.21 | **15.632** | 25.290 | 0.6848 | -6.373 | 15.11 / 16.17 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 40.32 | **14.685** | 16.233 | -3.9929 | 14.578 | 14.15 / 15.24 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.20 | **12.716** | 22.254 | 0.4554 | -8.438 | 12.71 / 12.72 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.53 | **12.405** | 20.125 | 0.7345 | 2.928 | 12.30 / 12.51 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 21.67 | **11.693** | 23.348 | 0.6142 | -6.593 | 11.27 / 12.12 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.25 | **11.623** | 13.746 | -1.5587 | 9.620 | 11.31 / 11.97 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.02 | **11.522** | 16.909 | 0.6583 | -4.011 | 11.52 / 11.52 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.63 | **11.213** | 15.903 | 0.4822 | 3.972 | 11.19 / 11.23 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 11.95 | **10.802** | 13.533 | -0.6842 | -10.342 | 11.23 / 10.37 |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 416 | 15.91 | 24.70 | **10.624** | 12.857 | -3.1697 | 8.790 | 10.45 / 10.79 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.86 | **10.573** | 18.790 | 0.6894 | 5.801 | 10.24 / 10.91 |

## [v2] `lag_gbdt` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.024** | Mean Station MAE: **6.721** | Median Station RMSE: **7.818**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.42 | **3.618** | 4.616 | 0.7382 | 1.982 | 3.62 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.04 | **3.673** | 5.110 | 0.6639 | 1.036 | 3.67 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.26 | **3.964** | 5.804 | 0.4990 | 2.080 | 3.96 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.27 | **3.976** | 5.501 | 0.6390 | 1.698 | 3.98 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.84 | **4.006** | 5.704 | 0.6001 | 1.379 | 4.01 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 20.84 | **4.012** | 5.201 | 0.7216 | 1.252 | 4.01 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.48 | **4.043** | 5.733 | 0.5345 | -0.092 | 4.04 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.78 | **4.179** | 5.519 | 0.7499 | 0.442 | 4.18 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 24.23 | **4.198** | 5.792 | 0.6839 | 1.516 | 4.20 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 23.24 | **4.261** | 5.679 | 0.7117 | 2.387 | 4.26 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 17.70 | **4.272** | 5.623 | 0.3976 | 2.888 | 4.27 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 25.10 | **4.351** | 6.031 | 0.6700 | 1.530 | 4.35 / — |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 22.12 | 22.68 | **4.384** | 5.963 | 0.7219 | 0.559 | 4.38 / — |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 454 | 24.15 | 25.64 | **4.447** | 6.167 | 0.6965 | 1.489 | 4.45 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 24.95 | **4.456** | 6.072 | 0.6376 | 2.256 | 4.46 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 54.24 | **34.637** | 62.486 | 0.5146 | -22.993 | 34.64 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 34.87 | **21.890** | 41.664 | 0.4649 | -11.404 | 21.89 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 41.16 | **21.485** | 48.431 | 0.5355 | -10.655 | 21.48 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 37.39 | **19.009** | 37.169 | 0.5622 | -13.838 | 19.01 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.26 | **17.585** | 28.489 | 0.5969 | -7.803 | 17.59 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 39.41 | **12.369** | 20.490 | 0.7258 | 1.670 | 12.37 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.20 | **12.367** | 21.336 | 0.5005 | -7.550 | 12.37 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 27.77 | **12.058** | 20.440 | 0.6295 | 5.983 | 12.06 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.59 | **11.986** | 16.401 | 0.4470 | 5.951 | 11.99 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.04 | **11.771** | 18.252 | 0.5996 | -2.812 | 11.77 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 23.56 | **11.765** | 24.013 | 0.5752 | -4.158 | 11.77 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 39.65 | **10.487** | 12.407 | -1.1414 | 9.834 | 10.49 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 29.23 | **10.386** | 24.831 | 0.6626 | -8.349 | 10.39 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 27.85 | **10.222** | 12.482 | 0.0358 | 8.539 | 10.22 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.09 | **9.956** | 10.667 | -4.7682 | 9.882 | 9.96 / — |

## [v2] `lag_gbdt` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.162** | Mean Station MAE: **6.864** | Median Station RMSE: **7.874**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.60 | **3.748** | 4.807 | 0.7129 | 2.167 | 3.62 / 3.88 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.27 | **3.857** | 5.216 | 0.6481 | 1.318 | 3.67 / 4.04 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.25 | **3.969** | 5.307 | 0.7099 | 0.664 | 4.01 / 3.92 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.66 | **4.036** | 5.738 | 0.5876 | 1.288 | 4.01 / 4.07 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.44 | **4.059** | 5.535 | 0.6201 | 1.922 | 3.98 / 4.15 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.43 | **4.092** | 5.858 | 0.4889 | 2.292 | 3.96 / 4.23 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.69 | **4.097** | 5.800 | 0.5196 | 0.051 | 4.04 / 4.15 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.94 | **4.288** | 5.662 | 0.7377 | 0.582 | 4.18 / 4.40 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.88 | **4.343** | 5.762 | 0.3535 | 2.921 | 4.27 / 4.42 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 24.41 | **4.392** | 6.030 | 0.6610 | 1.948 | 4.20 / 4.59 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.09 | **4.450** | 6.004 | 0.6891 | -0.105 | 4.48 / 4.42 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 22.91 | **4.456** | 6.046 | 0.7173 | 0.691 | 4.38 / 4.53 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 25.29 | **4.483** | 6.089 | 0.6694 | 1.599 | 4.35 / 4.62 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.49 | **4.486** | 5.877 | 0.6832 | 2.758 | 4.26 / 4.72 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.77 | **4.486** | 5.750 | 0.7700 | 1.637 | 4.50 / 4.48 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.59 | **36.261** | 65.207 | 0.4708 | -24.757 | 34.64 / 37.88 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 34.49 | **22.609** | 42.828 | 0.4424 | -12.583 | 21.89 / 23.34 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.43 | **21.897** | 49.459 | 0.5143 | -11.060 | 21.48 / 22.32 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 36.74 | **19.246** | 37.881 | 0.5453 | -14.444 | 19.01 / 19.48 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.52 | **17.911** | 29.231 | 0.5789 | -8.057 | 17.59 / 18.25 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.64 | **12.529** | 20.724 | 0.7185 | 1.031 | 12.37 / 12.69 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.28 | **12.294** | 21.248 | 0.5035 | -7.356 | 12.37 / 12.22 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.96 | **12.221** | 20.567 | 0.6279 | 5.901 | 12.06 / 12.39 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.07 | **12.100** | 24.246 | 0.5840 | -4.191 | 11.77 / 12.44 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.60 | **12.053** | 16.403 | 0.4491 | 5.945 | 11.99 / 12.12 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.86 | **11.712** | 18.358 | 0.5972 | -3.174 | 11.77 / 11.65 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.28 | **11.359** | 13.332 | -1.4067 | 10.648 | 10.49 / 12.31 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 29.22 | **10.526** | 25.526 | 0.6471 | -8.401 | 10.39 / 10.67 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.00 | **10.429** | 12.711 | 0.0006 | 8.725 | 10.22 / 10.64 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.25 | **9.809** | 12.367 | -0.4066 | -9.036 | 10.30 / 9.31 |

## [v2] `lag_gbdt` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.257** | Mean Station MAE: **7.026** | Median Station RMSE: **8.039**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.78 | **3.880** | 4.994 | 0.6863 | 2.356 | — / 3.88 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 19.65 | **3.924** | 5.414 | 0.6980 | 0.064 | — / 3.92 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 19.50 | **4.044** | 5.321 | 0.6319 | 1.604 | — / 4.04 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 25.46 | **4.066** | 5.772 | 0.5743 | 1.194 | — / 4.07 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.61 | **4.147** | 5.571 | 0.5985 | 2.158 | — / 4.15 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.90 | **4.152** | 5.869 | 0.5036 | 0.201 | — / 4.15 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.61 | **4.227** | 5.914 | 0.4782 | 2.516 | — / 4.23 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 24.10 | **4.398** | 5.803 | 0.7256 | 0.722 | — / 4.40 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 18.08 | **4.422** | 5.914 | 0.3013 | 2.957 | — / 4.42 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.29 | **4.423** | 5.989 | 0.6875 | 0.086 | — / 4.42 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.74 | **4.477** | 5.803 | 0.7661 | 1.595 | — / 4.48 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 488 | 22.32 | 23.15 | **4.528** | 6.129 | 0.7126 | 0.824 | — / 4.53 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 24.60 | **4.591** | 6.265 | 0.6377 | 2.390 | — / 4.59 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.48 | **4.622** | 6.148 | 0.6687 | 1.672 | — / 4.62 |
| `OPENAQ_6326620` | At Nong Lu Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 56 | 19.80 | 18.07 | **4.654** | 5.978 | 0.7936 | -1.726 | — / 4.65 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 50.94 | **37.884** | 67.818 | 0.4269 | -26.521 | — / 37.88 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 34.10 | **23.341** | 43.982 | 0.4200 | -13.783 | — / 23.34 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.69 | **22.318** | 50.487 | 0.4925 | -11.474 | — / 22.32 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 36.08 | **19.484** | 38.584 | 0.5282 | -15.053 | — / 19.48 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 43.80 | **18.251** | 29.984 | 0.5603 | -8.322 | — / 18.25 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 37.85 | **12.691** | 20.959 | 0.7109 | 0.382 | — / 12.69 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 24.59 | **12.443** | 24.481 | 0.5922 | -4.225 | — / 12.44 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 28.16 | **12.389** | 20.696 | 0.6262 | 5.816 | — / 12.39 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 40.96 | **12.309** | 14.270 | -1.6828 | 11.533 | — / 12.31 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.37 | **12.222** | 21.161 | 0.5065 | -7.164 | — / 12.22 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.62 | **12.121** | 16.406 | 0.4513 | 5.939 | — / 12.12 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 26.68 | **11.653** | 18.465 | 0.5948 | -3.538 | — / 11.65 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 29.22 | **10.666** | 26.207 | 0.6318 | -8.453 | — / 10.67 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.14 | **10.640** | 12.939 | -0.0351 | 8.912 | — / 10.64 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 39.68 | **10.146** | 11.561 | -0.5251 | 9.887 | — / 10.15 |

## [v2] `lag_gbdt` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.067** | Mean Station MAE: **6.829** | Median Station RMSE: **7.747**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.54 | **3.712** | 4.703 | 0.7251 | 2.101 | 3.74 / 3.68 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.07 | **3.779** | 5.101 | 0.6635 | 1.123 | 3.69 / 3.87 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.16 | **3.891** | 5.354 | 0.6446 | 1.649 | 3.95 / 3.83 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.62 | **3.944** | 5.617 | 0.6048 | 1.256 | 3.98 / 3.91 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.19 | **3.986** | 5.677 | 0.5200 | 2.052 | 3.99 / 3.98 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.48 | **3.988** | 5.273 | 0.7136 | 0.898 | 4.00 / 3.98 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.21 | **4.070** | 5.781 | 0.5228 | -0.422 | 4.07 / 4.07 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.11 | **4.281** | 5.648 | 0.7074 | 2.375 | 4.28 / 4.29 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.13 | **4.308** | 5.602 | 0.7817 | 1.000 | 4.32 / 4.30 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 24.15 | **4.317** | 5.980 | 0.6666 | 1.684 | 4.28 / 4.36 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 901 | 24.13 | 25.06 | **4.362** | 6.182 | 0.6931 | 0.932 | 4.36 / 4.36 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 24.44 | **4.363** | 5.727 | 0.7317 | 1.084 | 4.35 / 4.38 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.90 | **4.377** | 5.760 | 0.3540 | 2.943 | 4.23 / 4.54 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 24.57 | **4.379** | 5.963 | 0.6933 | -0.625 | 4.47 / 4.29 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 22.76 | **4.425** | 6.048 | 0.7171 | 0.536 | 4.42 / 4.42 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 51.29 | **36.772** | 66.446 | 0.4505 | -26.057 | 35.95 / 37.59 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 34.52 | **22.512** | 42.643 | 0.4472 | -12.547 | 21.92 / 23.11 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.01 | **21.837** | 48.994 | 0.5234 | -10.486 | 21.78 / 21.89 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 36.97 | **19.342** | 37.863 | 0.5457 | -14.208 | 19.23 / 19.46 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.49 | **17.919** | 29.018 | 0.5850 | -8.091 | 17.53 / 18.32 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 39.17 | **12.838** | 21.221 | 0.7048 | 1.569 | 12.66 / 13.01 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.29 | **12.280** | 21.279 | 0.5021 | -7.345 | 12.24 / 12.32 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.88 | **12.276** | 20.680 | 0.6238 | 5.817 | 12.16 / 12.39 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.79 | **12.255** | 24.583 | 0.5723 | -4.466 | 11.88 / 12.63 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.70 | **12.098** | 16.433 | 0.4472 | 6.037 | 12.11 / 12.08 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.47 | **12.053** | 18.823 | 0.5766 | -3.560 | 12.11 / 11.99 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.05 | **11.170** | 13.095 | -1.3222 | 10.418 | 10.63 / 11.76 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 34.17 | **10.547** | 14.311 | 0.6593 | 4.596 | 10.37 / 10.73 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.14 | **10.530** | 12.691 | 0.0037 | 8.867 | 10.38 / 10.68 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 29.09 | **10.513** | 25.545 | 0.6465 | -8.531 | 10.46 / 10.56 |

## [v2] `lag_gbdt` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.114** | Mean Station MAE: **6.779** | Median Station RMSE: **8.032**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.30 | **3.709** | 5.463 | 0.5563 | 1.125 | 3.71 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.12 | **3.867** | 5.412 | 0.6229 | 0.111 | 3.87 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 24.46 | **4.012** | 5.607 | 0.6135 | -0.005 | 4.01 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.72 | **4.122** | 5.805 | 0.5978 | 1.145 | 4.12 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.01 | **4.155** | 5.559 | 0.5856 | 2.260 | 4.16 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.10 | **4.165** | 5.710 | 0.6928 | 0.395 | 4.17 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 17.52 | **4.238** | 5.462 | 0.1602 | 2.286 | 4.24 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.00 | **4.293** | 6.017 | 0.6716 | 0.430 | 4.29 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.98 | **4.296** | 5.829 | 0.6660 | 1.297 | 4.30 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.84 | **4.325** | 5.706 | 0.5578 | 2.742 | 4.33 / — |
| `OPENAQ_368406` | 80th Anniversary Commemoration Park | ภาคกลางและตะวันตก | 490 | 21.86 | 23.85 | **4.325** | 6.041 | 0.6081 | 1.992 | 4.33 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.55 | **4.363** | 6.155 | 0.4635 | -0.019 | 4.36 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 24.36 | **4.388** | 5.874 | 0.7598 | 0.243 | 4.39 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.96 | **4.395** | 5.767 | 0.6387 | 1.719 | 4.39 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.95 | **4.396** | 5.637 | 0.6096 | 2.514 | 4.40 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 52.74 | **33.174** | 61.786 | 0.5255 | -24.497 | 33.17 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 33.79 | **22.010** | 41.369 | 0.4724 | -12.482 | 22.01 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 41.42 | **20.320** | 47.151 | 0.5598 | -10.391 | 20.32 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 42.03 | **17.605** | 31.491 | 0.6858 | -9.198 | 17.61 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.14 | **16.407** | 25.288 | 0.6824 | -5.928 | 16.41 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 37.69 | **13.763** | 22.725 | 0.6628 | -0.059 | 13.76 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 26.42 | **13.089** | 19.794 | 0.5291 | -3.436 | 13.09 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.49 | **13.068** | 23.101 | 0.4144 | -8.257 | 13.07 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 26.98 | **12.184** | 17.243 | 0.3887 | 4.351 | 12.18 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 24.07 | **11.682** | 22.933 | 0.6125 | -3.641 | 11.68 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 32.08 | **10.742** | 16.262 | 0.4100 | 2.553 | 10.74 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.60 | **10.654** | 12.163 | -6.4993 | 10.386 | 10.65 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 31.87 | **10.503** | 23.591 | 0.6954 | -5.704 | 10.50 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 25.74 | **10.493** | 18.755 | 0.6881 | 3.952 | 10.49 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 38.96 | **10.171** | 13.910 | 0.7323 | 2.496 | 10.17 / — |

## [v2] `lag_gbdt` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.136** | Mean Station MAE: **6.884** | Median Station RMSE: **8.013**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.57 | **3.825** | 5.516 | 0.5468 | 1.433 | 3.71 / 3.95 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.20 | **3.912** | 5.423 | 0.6196 | 0.252 | 3.87 / 3.96 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.29 | **3.985** | 5.559 | 0.6129 | -0.074 | 4.01 / 3.96 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.77 | **4.068** | 5.657 | 0.6031 | 1.258 | 4.12 / 4.01 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.52 | **4.228** | 5.725 | 0.6945 | 1.053 | 4.17 / 4.29 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.15 | **4.274** | 5.702 | 0.5651 | 2.535 | 4.16 / 4.39 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.09 | **4.301** | 5.621 | 0.5542 | 2.874 | 4.33 / 4.27 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.73 | **4.317** | 6.062 | 0.4751 | 0.091 | 4.36 / 4.27 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 24.14 | **4.330** | 5.842 | 0.6614 | 1.574 | 4.30 / 4.37 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.39 | **4.353** | 6.039 | 0.6748 | 0.705 | 4.29 / 4.42 |
| `OPENAQ_368406` | 80th Anniversary Commemoration Park | ภาคกลางและตะวันตก | 971 | 21.84 | 24.08 | **4.354** | 6.022 | 0.6098 | 2.248 | 4.33 / 4.38 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.02 | **4.359** | 6.227 | 0.6456 | 1.485 | 4.40 / 4.32 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 24.34 | **4.375** | 5.790 | 0.7668 | 0.210 | 4.39 / 4.36 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 21.88 | **4.396** | 6.062 | 0.7158 | -0.339 | 4.47 / 4.32 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 20.19 | **4.405** | 5.805 | 0.6342 | 1.989 | 4.39 / 4.42 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 51.76 | **34.818** | 64.017 | 0.4900 | -25.583 | 33.17 / 36.46 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.94 | **22.675** | 42.031 | 0.4630 | -13.129 | 22.01 / 23.35 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.83 | **20.598** | 47.775 | 0.5468 | -10.665 | 20.32 / 20.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.66 | **18.191** | 32.526 | 0.6647 | -9.525 | 17.61 / 18.78 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.16 | **16.892** | 26.081 | 0.6647 | -6.419 | 16.41 / 17.40 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 37.23 | **13.536** | 22.366 | 0.6721 | -0.378 | 13.76 / 13.31 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 25.95 | **13.300** | 20.407 | 0.5023 | -4.086 | 13.09 / 13.51 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.46 | **12.947** | 22.962 | 0.4202 | -8.177 | 13.07 / 12.83 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.81 | **12.325** | 23.545 | 0.6077 | -3.446 | 11.68 / 12.98 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.18 | **12.318** | 17.255 | 0.3905 | 4.519 | 12.18 / 12.46 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 26.44 | **11.032** | 19.425 | 0.6681 | 4.379 | 10.49 / 11.58 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 31.73 | **10.807** | 24.427 | 0.6768 | -5.889 | 10.50 / 11.11 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 31.71 | **10.636** | 16.187 | 0.4169 | 2.290 | 10.74 / 10.53 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.97 | **10.320** | 13.134 | -0.5864 | -9.319 | 10.91 / 9.73 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 39.23 | **10.261** | 14.016 | 0.7260 | 2.798 | 10.17 / 10.35 |

## [v2] `lag_gbdt` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.180** | Mean Station MAE: **6.983** | Median Station RMSE: **7.874**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 19.85 | **3.947** | 5.573 | 0.5367 | 1.758 | — / 3.95 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 24.13 | **3.957** | 5.510 | 0.6121 | -0.144 | — / 3.96 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.29 | **3.958** | 5.433 | 0.6162 | 0.395 | — / 3.96 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.83 | **4.012** | 5.498 | 0.6090 | 1.377 | — / 4.01 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.91 | **4.270** | 5.964 | 0.4874 | 0.206 | — / 4.27 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 19.37 | **4.273** | 5.521 | 0.5495 | 3.027 | — / 4.27 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.94 | **4.293** | 5.740 | 0.6958 | 1.726 | — / 4.29 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 488 | 22.32 | 21.98 | **4.318** | 5.890 | 0.7346 | -0.339 | — / 4.32 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.08 | **4.318** | 6.052 | 0.6609 | 1.600 | — / 4.32 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.85 | **4.339** | 5.633 | 0.6240 | 1.612 | — / 4.34 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 24.32 | **4.362** | 5.703 | 0.7740 | 0.175 | — / 4.36 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 24.29 | **4.365** | 5.855 | 0.6566 | 1.854 | — / 4.37 |
| `OPENAQ_368406` | 80th Anniversary Commemoration Park | ภาคกลางและตะวันตก | 481 | 21.81 | 24.32 | **4.383** | 6.003 | 0.6116 | 2.509 | — / 4.38 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 20.30 | **4.395** | 5.844 | 0.5442 | 2.814 | — / 4.39 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.79 | **4.397** | 5.692 | 0.7133 | 1.293 | — / 4.40 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 50.79 | **36.461** | 66.174 | 0.4544 | -26.669 | — / 36.46 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 34.10 | **23.353** | 42.694 | 0.4534 | -13.788 | — / 23.35 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 40.22 | **20.882** | 48.403 | 0.5335 | -10.944 | — / 20.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.28 | **18.781** | 33.536 | 0.6436 | -9.854 | — / 18.78 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 45.19 | **17.397** | 26.881 | 0.6466 | -6.931 | — / 17.40 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 25.47 | **13.512** | 21.006 | 0.4755 | -4.740 | — / 13.51 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 36.77 | **13.306** | 21.997 | 0.6816 | -0.701 | — / 13.31 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.57 | **12.982** | 24.154 | 0.6030 | -3.246 | — / 12.98 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.43 | **12.826** | 22.823 | 0.4259 | -8.097 | — / 12.83 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.38 | **12.456** | 17.267 | 0.3922 | 4.693 | — / 12.46 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 27.15 | **11.583** | 20.086 | 0.6479 | 4.816 | — / 11.58 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 31.60 | **11.113** | 25.241 | 0.6584 | -6.075 | — / 11.11 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 38.65 | **10.770** | 12.129 | -0.9382 | 9.226 | — / 10.77 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 31.34 | **10.529** | 16.111 | 0.4239 | 2.024 | — / 10.53 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 39.51 | **10.352** | 14.123 | 0.7195 | 3.106 | — / 10.35 |

## [v2] `lag_gbdt` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.180** | Mean Station MAE: **6.909** | Median Station RMSE: **8.151**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 16.88 | **3.863** | 5.058 | 0.2816 | 1.623 | 3.86 / 3.86 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.64 | **3.873** | 5.492 | 0.5507 | 1.505 | 3.84 / 3.90 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.94 | **3.878** | 5.483 | 0.6111 | -0.010 | 3.86 / 3.89 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.42 | **4.011** | 5.580 | 0.6099 | 0.051 | 4.04 / 3.98 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.54 | **4.040** | 5.591 | 0.6123 | 1.021 | 4.08 / 4.00 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.70 | **4.117** | 5.530 | 0.5910 | 2.080 | 4.04 / 4.19 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.48 | **4.223** | 6.052 | 0.4769 | -0.155 | 4.18 / 4.26 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.78 | **4.320** | 5.840 | 0.6821 | 1.317 | 4.34 / 4.30 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 24.05 | **4.349** | 5.876 | 0.7599 | -0.083 | 4.31 / 4.39 |
| `OPENAQ_368406` | 80th Anniversary Commemoration Park | ภาคกลางและตะวันตก | 971 | 21.84 | 24.05 | **4.350** | 5.940 | 0.6204 | 2.213 | 4.37 / 4.33 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.91 | **4.372** | 5.868 | 0.3733 | 2.412 | 4.43 / 4.31 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 24.29 | **4.390** | 5.867 | 0.6585 | 1.726 | 4.41 / 4.37 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.83 | **4.391** | 5.614 | 0.6083 | 2.398 | 4.31 / 4.47 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 21.89 | **4.425** | 6.158 | 0.7067 | -0.332 | 4.50 / 4.35 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.64 | **4.480** | 6.151 | 0.6627 | 0.957 | 4.48 / 4.48 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 51.76 | **34.580** | 63.955 | 0.4910 | -25.589 | 33.64 / 35.52 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 34.46 | **22.473** | 41.771 | 0.4696 | -12.610 | 21.97 / 22.98 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.42 | **20.640** | 47.530 | 0.5515 | -10.074 | 20.49 / 20.79 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 43.69 | **18.259** | 31.603 | 0.6835 | -7.487 | 18.09 / 18.43 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.04 | **17.053** | 26.211 | 0.6614 | -6.539 | 16.72 / 17.40 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 37.71 | **13.873** | 22.814 | 0.6588 | 0.106 | 13.89 / 13.86 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 25.98 | **13.396** | 20.435 | 0.5009 | -4.052 | 13.30 / 13.49 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.81 | **12.781** | 22.514 | 0.4426 | -7.825 | 12.80 / 12.76 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.29 | **12.312** | 23.655 | 0.6040 | -3.973 | 11.87 / 12.76 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.23 | **12.253** | 17.275 | 0.3890 | 4.567 | 12.26 / 12.25 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 26.83 | **11.235** | 19.689 | 0.6590 | 4.767 | 11.06 / 11.41 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 32.22 | **10.785** | 16.610 | 0.3861 | 2.797 | 11.00 / 10.57 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 31.82 | **10.715** | 24.234 | 0.6819 | -5.804 | 10.62 / 10.81 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 38.55 | **10.708** | 12.038 | -0.9624 | 8.925 | 10.28 / 11.17 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.84 | **10.418** | 13.236 | -0.6110 | -9.454 | 10.85 / 9.99 |

## [v2] `ssm_gru_vsn` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.726** | Mean Station MAE: **6.619** | Median Station RMSE: **7.807**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.98 | **3.905** | 5.676 | 0.5624 | 1.883 | 3.90 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.57 | **4.034** | 5.468 | 0.6326 | 2.125 | 4.03 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.64 | **4.058** | 5.708 | 0.7087 | 1.791 | 4.06 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.56 | **4.098** | 5.663 | 0.5873 | 0.553 | 4.10 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.35 | **4.195** | 5.951 | 0.5251 | 2.603 | 4.20 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.32 | **4.196** | 6.366 | 0.3974 | 2.135 | 4.20 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.53 | **4.242** | 5.952 | 0.4020 | 1.885 | 4.24 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.67 | **4.307** | 5.893 | 0.6850 | 0.098 | 4.31 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.75 | **4.313** | 6.059 | 0.5989 | 1.342 | 4.31 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 24.47 | **4.331** | 5.739 | 0.7707 | 0.353 | 4.33 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.78 | **4.416** | 5.730 | 0.4685 | 2.797 | 4.42 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.86 | **4.421** | 6.226 | 0.5375 | 2.288 | 4.42 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.59 | **4.461** | 6.256 | 0.6313 | 0.878 | 4.46 / — |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 430 | 19.09 | 20.89 | **4.496** | 6.229 | 0.7867 | 1.795 | 4.50 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.18 | **4.520** | 6.222 | 0.7769 | -0.402 | 4.52 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.61 | **29.334** | 53.230 | 0.6478 | -18.626 | 29.33 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 35.27 | **19.119** | 37.739 | 0.5609 | -11.005 | 19.12 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 37.32 | **18.146** | 35.187 | 0.6077 | -13.911 | 18.15 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 42.58 | **17.392** | 39.758 | 0.6870 | -9.241 | 17.39 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.68 | **15.691** | 25.447 | 0.6784 | -7.389 | 15.69 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 24.57 | **13.411** | 14.409 | -9.5242 | 13.354 | 13.41 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.77 | **13.244** | 22.287 | 0.4550 | -7.974 | 13.24 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 43.35 | **12.528** | 20.751 | 0.7188 | 5.602 | 12.53 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.86 | **12.275** | 17.118 | 0.3976 | 5.222 | 12.28 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 38.29 | **12.016** | 21.161 | 0.2440 | 8.985 | 12.02 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 30.48 | **11.909** | 22.104 | 0.5667 | 8.686 | 11.91 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 22.56 | **11.802** | 24.595 | 0.5543 | -5.157 | 11.80 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 39.00 | **10.508** | 12.543 | -1.1885 | 9.181 | 10.51 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 25.30 | **10.137** | 16.802 | 0.6607 | -4.555 | 10.14 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 41.48 | **10.051** | 14.146 | 0.7231 | 5.016 | 10.05 / — |

## [v2] `ssm_gru_vsn` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.995** | Mean Station MAE: **6.827** | Median Station RMSE: **8.021**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.22 | **4.169** | 5.682 | 0.5824 | 1.268 | 4.10 / 4.24 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.95 | **4.298** | 5.785 | 0.5278 | 2.740 | 3.90 / 4.75 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.22 | **4.331** | 5.731 | 0.7313 | -1.137 | 4.53 / 4.13 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.08 | **4.356** | 5.893 | 0.5684 | 2.646 | 4.03 / 4.69 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.28 | **4.377** | 5.940 | 0.6764 | 2.543 | 4.06 / 4.71 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.27 | **4.392** | 6.031 | 0.5866 | 1.943 | 4.31 / 4.47 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.42 | **4.408** | 5.741 | 0.7708 | 1.289 | 4.33 / 4.49 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.77 | **4.437** | 5.985 | 0.6806 | 1.080 | 4.31 / 4.57 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.67 | **4.468** | 6.173 | 0.6714 | 0.475 | 4.68 / 4.25 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.39 | **4.478** | 6.238 | 0.4442 | -0.247 | 4.62 / 4.33 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 26.20 | **4.510** | 6.218 | 0.5205 | 2.684 | 4.42 / 4.60 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 21.15 | **4.517** | 6.392 | 0.3914 | 3.013 | 4.20 / 4.86 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 26.04 | **4.550** | 6.309 | 0.7684 | -0.436 | 4.52 / 4.58 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 24.52 | **4.552** | 6.289 | 0.6076 | 1.952 | 4.61 / 4.50 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.23 | **4.565** | 6.257 | 0.7340 | 0.527 | 4.53 / 4.60 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.48 | **31.060** | 55.245 | 0.6202 | -19.864 | 29.33 / 32.79 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.41 | **20.014** | 38.262 | 0.5550 | -10.664 | 19.12 / 20.93 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 43.10 | **18.193** | 40.705 | 0.6710 | -8.388 | 17.39 / 19.01 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.85 | **17.366** | 33.148 | 0.6518 | -11.334 | 18.15 / 16.58 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.72 | **15.227** | 24.780 | 0.6973 | -6.862 | 15.69 / 14.74 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 25.10 | **13.794** | 14.911 | -10.1746 | 13.758 | 13.41 / 14.18 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.70 | **13.070** | 22.076 | 0.4641 | -7.941 | 13.24 / 12.90 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.82 | **12.792** | 22.625 | 0.5497 | 9.758 | 11.91 / 13.70 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.89 | **12.435** | 17.249 | 0.3909 | 5.236 | 12.28 / 12.60 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.72 | **12.276** | 13.231 | -2.3166 | 10.976 | 10.97 / 13.64 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.88 | **12.164** | 19.807 | 0.7428 | 5.274 | 12.53 / 11.79 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.45 | **12.086** | 21.020 | 0.2649 | 8.870 | 12.02 / 12.16 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.16 | **11.857** | 23.386 | 0.6130 | -4.096 | 11.80 / 11.91 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 40.17 | **11.543** | 13.216 | -1.3652 | 10.538 | 10.51 / 12.67 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.79 | **10.638** | 14.715 | 0.6980 | 5.355 | 10.05 / 11.24 |

## [v2] `ssm_gru_vsn` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.154** | Mean Station MAE: **7.028** | Median Station RMSE: **8.132**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.44 | **4.134** | 5.560 | 0.7480 | -0.941 | — / 4.13 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 19.89 | **4.242** | 5.701 | 0.5774 | 1.994 | — / 4.24 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.50 | **4.254** | 5.779 | 0.7091 | 0.300 | — / 4.25 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.55 | **4.335** | 6.092 | 0.4651 | -0.149 | — / 4.33 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 25.67 | **4.407** | 6.287 | 0.6805 | 1.568 | — / 4.41 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 19.79 | **4.471** | 6.003 | 0.5730 | 2.550 | — / 4.47 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 26.40 | **4.488** | 5.742 | 0.7709 | 2.255 | — / 4.49 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 24.99 | **4.495** | 6.191 | 0.6160 | 2.553 | — / 4.50 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.92 | **4.572** | 6.079 | 0.6761 | 2.107 | — / 4.57 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 25.89 | **4.581** | 6.397 | 0.7596 | -0.470 | — / 4.58 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.88 | **4.598** | 6.278 | 0.7333 | 1.157 | — / 4.60 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 26.55 | **4.604** | 6.210 | 0.5012 | 3.100 | — / 4.60 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 18.61 | **4.686** | 6.298 | 0.5011 | 3.180 | — / 4.69 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 24.86 | **4.691** | 6.367 | 0.6257 | 2.647 | — / 4.69 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 23.95 | **4.714** | 6.175 | 0.6403 | 3.335 | — / 4.71 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.36 | **32.786** | 57.189 | 0.5925 | -21.102 | — / 32.79 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.57 | **20.926** | 38.788 | 0.5489 | -10.316 | — / 20.93 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 43.64 | **19.012** | 41.650 | 0.6546 | -7.517 | — / 19.01 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 42.39 | **16.580** | 30.959 | 0.6963 | -8.740 | — / 16.58 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 45.81 | **14.743** | 24.066 | 0.7167 | -6.314 | — / 14.74 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 25.64 | **14.179** | 15.401 | -10.8391 | 14.164 | — / 14.18 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 33.19 | **13.695** | 23.146 | 0.5325 | 10.853 | — / 13.70 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.62 | **12.898** | 21.864 | 0.4732 | -7.909 | — / 12.90 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 41.44 | **12.669** | 13.912 | -1.5499 | 12.014 | — / 12.67 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.93 | **12.601** | 17.383 | 0.3840 | 5.251 | — / 12.60 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 38.61 | **12.159** | 20.870 | 0.2862 | 8.748 | — / 12.16 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 40.82 | **12.042** | 14.195 | -1.2993 | 11.023 | — / 12.04 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.80 | **11.913** | 22.082 | 0.6682 | -3.011 | — / 11.91 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 42.41 | **11.794** | 18.801 | 0.7674 | 4.941 | — / 11.79 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 42.11 | **11.238** | 15.275 | 0.6719 | 5.701 | — / 11.24 |

## [v2] `ssm_gru_vsn` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.009** | Mean Station MAE: **6.933** | Median Station RMSE: **8.093**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.96 | **3.942** | 5.468 | 0.6132 | 0.008 | 3.94 / 3.94 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.07 | **4.169** | 5.566 | 0.7845 | 0.936 | 4.24 / 4.10 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.73 | **4.333** | 5.910 | 0.7627 | 0.022 | 4.37 / 4.30 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.65 | **4.408** | 6.152 | 0.4938 | 3.031 | 4.31 / 4.51 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.72 | **4.480** | 5.954 | 0.7100 | 0.361 | 4.51 / 4.45 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.41 | **4.529** | 6.248 | 0.6431 | 1.879 | 4.50 / 4.56 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 25.97 | **4.537** | 6.165 | 0.6611 | 2.287 | 4.49 / 4.59 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 27.20 | **4.551** | 6.210 | 0.7757 | 0.727 | 4.58 / 4.52 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 18.52 | **4.592** | 6.138 | 0.3143 | 3.018 | 4.60 / 4.58 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.75 | **4.603** | 6.387 | 0.4931 | 3.312 | 4.60 / 4.60 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 21.48 | **4.613** | 6.498 | 0.6149 | 1.823 | 4.58 / 4.65 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.29 | **4.617** | 6.455 | 0.4050 | -0.350 | 4.62 / 4.61 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.42 | **4.626** | 6.392 | 0.6253 | 2.688 | 4.52 / 4.74 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.29 | **4.687** | 6.366 | 0.6505 | 0.091 | 4.72 / 4.66 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 21.45 | **4.726** | 6.923 | 0.2862 | 3.313 | 4.73 / 4.72 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.82 | **32.796** | 57.579 | 0.5874 | -20.527 | 32.05 / 33.54 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.22 | **20.821** | 39.274 | 0.5311 | -10.853 | 20.32 / 21.33 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 45.42 | **19.384** | 41.529 | 0.6576 | -6.069 | 19.12 / 19.66 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 38.72 | **17.484** | 33.421 | 0.6461 | -12.463 | 17.63 / 17.34 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.36 | **16.891** | 27.132 | 0.6372 | -6.218 | 16.50 / 17.29 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 26.16 | **14.839** | 15.897 | -11.7007 | 14.810 | 14.97 / 14.71 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 43.41 | **13.736** | 15.696 | -1.8326 | 13.431 | 13.79 / 13.68 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.07 | **13.324** | 22.009 | 0.5739 | 10.010 | 13.17 / 13.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.60 | **13.190** | 22.414 | 0.4476 | -8.035 | 13.25 / 13.13 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.79 | **13.107** | 17.899 | 0.3441 | 7.130 | 13.13 / 13.08 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.24 | **12.888** | 20.017 | 0.7373 | 7.639 | 12.94 / 12.83 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 39.92 | **12.471** | 19.460 | 0.3699 | 10.339 | 12.83 / 12.09 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 41.02 | **11.963** | 14.425 | -1.8178 | 11.386 | 11.24 / 12.75 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.02 | **11.635** | 23.776 | 0.6000 | -5.242 | 11.23 / 12.05 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 24.29 | **11.280** | 18.134 | 0.6070 | -5.744 | 11.31 / 11.25 |

## [v2] `ssm_gru_vsn` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.736** | Mean Station MAE: **6.826** | Median Station RMSE: **7.881**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 18.91 | **3.618** | 5.101 | 0.6130 | 0.735 | 3.62 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.31 | **3.703** | 5.060 | 0.6523 | 1.212 | 3.70 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.99 | **3.954** | 5.492 | 0.6118 | -0.011 | 3.95 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.82 | **4.045** | 5.654 | 0.5713 | 2.068 | 4.04 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.11 | **4.062** | 5.625 | 0.6563 | 0.874 | 4.06 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.05 | **4.086** | 5.715 | 0.6103 | 0.478 | 4.09 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 14.18 | **4.099** | 4.875 | 0.4899 | 3.671 | 4.10 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 21.37 | **4.109** | 5.634 | 0.7162 | 0.519 | 4.11 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.49 | **4.113** | 5.211 | 0.5604 | 2.510 | 4.11 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.78 | **4.147** | 5.519 | 0.6766 | 1.569 | 4.15 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 22.64 | **4.152** | 6.076 | 0.6651 | -0.931 | 4.15 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.49 | **4.257** | 6.330 | 0.6381 | 0.895 | 4.26 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 22.83 | **4.288** | 5.904 | 0.6574 | 0.143 | 4.29 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 20.89 | **4.296** | 6.172 | 0.6531 | 1.273 | 4.30 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.32 | **4.322** | 5.906 | 0.6713 | 0.610 | 4.32 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 49.99 | **36.564** | 66.353 | 0.4527 | -27.246 | 36.56 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 29.43 | **23.572** | 46.371 | 0.3371 | -16.838 | 23.57 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 37.05 | **22.055** | 50.191 | 0.5012 | -14.767 | 22.05 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 39.00 | **20.110** | 37.825 | 0.5466 | -12.226 | 20.11 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 41.97 | **16.967** | 28.450 | 0.5980 | -9.094 | 16.97 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 26.11 | **15.087** | 16.852 | -13.3963 | 14.903 | 15.09 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 37.81 | **14.313** | 23.789 | 0.6305 | 0.062 | 14.31 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.48 | **13.244** | 22.569 | 0.4411 | -8.268 | 13.24 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.59 | **12.540** | 17.463 | 0.3731 | 4.954 | 12.54 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 21.95 | **12.177** | 26.221 | 0.4935 | -5.761 | 12.18 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 23.96 | **11.389** | 15.477 | -9.6504 | 9.518 | 11.39 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.38 | **11.309** | 17.028 | 0.6515 | -2.478 | 11.31 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 25.60 | **10.194** | 17.839 | 0.7178 | 3.808 | 10.19 / — |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 206 | 15.98 | 24.45 | **10.070** | 11.878 | -2.5205 | 8.468 | 10.07 / — |
| `OPENAQ_225674` | Municipality Office, Nan | ภาคเหนือ | 437 | 39.36 | 33.67 | **10.033** | 16.291 | 0.7441 | -5.682 | 10.03 / — |

## [v2] `ssm_gru_vsn` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.861** | Mean Station MAE: **6.847** | Median Station RMSE: **7.998**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.28 | **3.633** | 4.983 | 0.6497 | 1.066 | 3.70 / 3.55 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.29 | **3.712** | 5.218 | 0.5945 | 1.155 | 3.62 / 3.81 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.33 | **3.875** | 5.437 | 0.6176 | -0.617 | 3.95 / 3.80 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 13.92 | **3.880** | 4.729 | 0.5401 | 3.410 | 4.10 / 3.64 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.67 | **4.078** | 5.506 | 0.6807 | 1.491 | 4.15 / 4.01 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.19 | **4.101** | 5.691 | 0.6485 | 0.983 | 4.06 / 4.14 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.16 | **4.104** | 5.958 | 0.6835 | -0.527 | 4.15 / 4.05 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.66 | **4.109** | 5.645 | 0.7077 | 0.921 | 4.11 / 4.11 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.36 | **4.110** | 5.722 | 0.5940 | 0.846 | 4.09 / 4.13 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.66 | **4.115** | 5.853 | 0.5418 | 2.040 | 4.04 / 4.19 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.89 | **4.117** | 5.603 | 0.4285 | 1.383 | 4.38 / 3.85 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.95 | **4.256** | 5.910 | 0.6744 | 0.481 | 4.32 / 4.19 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.41 | **4.258** | 6.247 | 0.6432 | 0.878 | 4.26 / 4.26 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.56 | **4.299** | 6.226 | 0.6465 | 0.907 | 4.30 / 4.30 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.30 | **4.301** | 6.090 | 0.5391 | 1.870 | 4.67 / 3.92 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 51.77 | **35.628** | 65.251 | 0.4701 | -25.582 | 36.56 / 34.69 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 30.97 | **23.574** | 45.766 | 0.3633 | -16.099 | 23.57 / 23.58 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 37.90 | **20.989** | 48.689 | 0.5293 | -13.594 | 22.05 / 19.90 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.93 | **18.926** | 35.343 | 0.6042 | -11.253 | 20.11 / 17.73 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.13 | **17.139** | 28.202 | 0.6080 | -8.452 | 16.97 / 17.32 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 24.93 | **13.810** | 15.710 | -11.4032 | 13.585 | 15.09 / 12.53 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 37.40 | **13.673** | 23.188 | 0.6475 | -0.201 | 14.31 / 13.02 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.14 | **13.086** | 22.524 | 0.4421 | -8.494 | 13.24 / 12.93 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.26 | **12.482** | 17.533 | 0.3707 | 4.599 | 12.54 / 12.42 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.04 | **12.323** | 25.735 | 0.5313 | -5.218 | 12.18 / 12.47 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.05 | **11.485** | 17.534 | 0.6326 | -2.983 | 11.31 / 11.66 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.26 | **11.328** | 13.641 | -1.1393 | 10.279 | 9.73 / 12.95 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 22.94 | **11.266** | 15.267 | -9.5766 | 8.480 | 11.39 / 11.14 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.30 | **10.851** | 18.745 | 0.6909 | 5.235 | 10.19 / 11.52 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.10 | **10.673** | 12.918 | -1.2596 | 9.472 | 9.35 / 12.11 |

## [v2] `ssm_gru_vsn` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.939** | Mean Station MAE: **6.878** | Median Station RMSE: **8.030**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.24 | **3.552** | 4.892 | 0.6462 | 0.896 | — / 3.55 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 13.64 | **3.637** | 4.563 | 0.5909 | 3.120 | — / 3.64 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 16.66 | **3.796** | 5.382 | 0.6234 | -1.231 | — / 3.80 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 19.69 | **3.812** | 5.339 | 0.5747 | 1.599 | — / 3.81 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.32 | **3.852** | 5.395 | 0.4232 | 0.963 | — / 3.85 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.53 | **3.923** | 5.449 | 0.6266 | 1.103 | — / 3.92 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.56 | **4.008** | 5.493 | 0.6849 | 1.412 | — / 4.01 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.71 | **4.055** | 5.831 | 0.7020 | -0.103 | — / 4.05 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 21.96 | **4.109** | 5.656 | 0.6983 | 1.345 | — / 4.11 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.68 | **4.135** | 5.730 | 0.5753 | 1.232 | — / 4.13 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.26 | **4.139** | 5.755 | 0.6407 | 1.092 | — / 4.14 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.50 | **4.186** | 6.048 | 0.5119 | 2.010 | — / 4.19 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.56 | **4.189** | 5.914 | 0.6771 | 0.350 | — / 4.19 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 16.70 | **4.239** | 5.747 | 0.6086 | -0.541 | — / 4.24 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.18 | **4.245** | 6.070 | 0.4690 | -1.518 | — / 4.25 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 53.54 | **34.692** | 64.130 | 0.4876 | -23.918 | — / 34.69 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 32.54 | **23.576** | 45.142 | 0.3890 | -15.346 | — / 23.58 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.77 | **19.900** | 47.105 | 0.5582 | -12.397 | — / 19.90 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 40.86 | **17.735** | 32.653 | 0.6621 | -10.273 | — / 17.73 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.34 | **17.317** | 27.941 | 0.6182 | -7.783 | — / 17.32 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 37.00 | **13.024** | 22.562 | 0.6650 | -0.468 | — / 13.02 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 41.99 | **12.946** | 15.336 | -1.6837 | 12.192 | — / 12.95 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 25.81 | **12.930** | 22.481 | 0.4430 | -8.718 | — / 12.93 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 23.74 | **12.525** | 14.469 | -9.4507 | 12.259 | — / 12.53 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 24.15 | **12.472** | 25.228 | 0.5669 | -4.663 | — / 12.47 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 26.92 | **12.422** | 17.604 | 0.3682 | 4.234 | — / 12.42 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 41.15 | **12.110** | 14.532 | -1.7819 | 11.725 | — / 12.11 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 26.72 | **11.663** | 18.028 | 0.6137 | -3.492 | — / 11.66 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 29.03 | **11.521** | 19.627 | 0.6638 | 6.694 | — / 11.52 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 21.91 | **11.143** | 15.055 | -9.4998 | 7.442 | — / 11.14 |

## [v2] `ssm_gru_vsn` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.731** | Mean Station MAE: **6.750** | Median Station RMSE: **7.726**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 18.26 | **3.489** | 5.095 | 0.6134 | 0.118 | 3.52 / 3.46 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.05 | **3.816** | 5.201 | 0.6382 | 1.433 | 3.84 / 3.79 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.80 | **3.864** | 5.401 | 0.6227 | -1.148 | 3.94 / 3.78 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 14.64 | **3.947** | 5.579 | 0.4335 | -0.866 | 3.98 / 3.91 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.17 | **3.982** | 5.581 | 0.6130 | 0.738 | 3.95 / 4.01 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.56 | **3.986** | 5.573 | 0.5618 | 1.345 | 4.07 / 3.89 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.48 | **3.994** | 4.886 | 0.6047 | 2.514 | 4.13 / 3.85 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 22.74 | **4.046** | 5.885 | 0.6834 | 0.206 | 4.02 / 4.07 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.65 | **4.052** | 5.485 | 0.6832 | 1.466 | 4.10 / 4.01 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.46 | **4.183** | 5.993 | 0.6724 | 0.804 | 4.14 / 4.23 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.51 | **4.236** | 5.813 | 0.6332 | 1.310 | 4.25 / 4.22 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.13 | **4.273** | 5.990 | 0.6800 | 0.440 | 4.29 / 4.25 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.02 | **4.278** | 6.034 | 0.6606 | 0.557 | 4.32 / 4.24 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.66 | **4.296** | 5.868 | 0.6842 | 0.926 | 4.24 / 4.35 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 22.75 | **4.305** | 6.055 | 0.7509 | -0.958 | 4.33 / 4.28 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 50.08 | **35.632** | 65.562 | 0.4651 | -27.268 | 35.63 / 35.63 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 29.61 | **24.255** | 47.266 | 0.3209 | -17.466 | 23.75 / 24.76 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.12 | **20.739** | 48.481 | 0.5333 | -11.372 | 20.90 / 20.58 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.42 | **19.560** | 36.863 | 0.5694 | -11.762 | 19.20 / 19.92 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 41.99 | **16.295** | 27.304 | 0.6326 | -9.596 | 15.87 / 16.74 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.28 | **14.869** | 24.690 | 0.6004 | 0.675 | 14.65 / 15.09 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.11 | **13.458** | 22.799 | 0.4284 | -8.531 | 13.56 / 13.36 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 21.89 | **13.200** | 27.028 | 0.4831 | -6.367 | 12.73 / 13.68 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 23.34 | **12.317** | 14.496 | -9.5601 | 11.998 | 12.39 / 12.24 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.02 | **11.910** | 13.821 | -1.1963 | 10.046 | 11.50 / 12.33 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.39 | **11.909** | 16.861 | 0.4180 | 4.729 | 11.79 / 12.03 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 24.80 | **11.892** | 17.987 | 0.6133 | -5.230 | 11.82 / 11.97 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.66 | **11.453** | 13.235 | -1.3718 | 10.027 | 11.16 / 11.77 |
| `OPENAQ_225674` | Municipality Office, Nan | ภาคเหนือ | 864 | 39.40 | 34.09 | **10.983** | 15.921 | 0.7545 | -5.316 | 10.88 / 11.09 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.29 | **10.622** | 13.767 | -0.7429 | -9.994 | 11.06 / 10.19 |

## [v2] `st_sat_gnn` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.939** | Mean Station MAE: **6.670** | Median Station RMSE: **8.011**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.54 | **3.725** | 5.198 | 0.6681 | 1.100 | 3.73 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 13.68 | **3.774** | 4.663 | 0.1084 | 1.656 | 3.77 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 16.10 | **4.113** | 5.106 | -0.1595 | 1.656 | 4.11 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 14.24 | **4.248** | 5.156 | -0.2674 | 3.222 | 4.25 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.04 | **4.283** | 5.653 | 0.5887 | 1.032 | 4.28 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.51 | **4.303** | 6.274 | 0.4426 | -0.060 | 4.30 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 14.61 | **4.376** | 5.488 | -0.5645 | 3.495 | 4.38 / — |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 312 | 13.10 | 15.70 | **4.496** | 5.795 | 0.0651 | 2.607 | 4.50 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 14.89 | **4.504** | 5.851 | -0.4776 | 2.798 | 4.50 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 18.24 | **4.519** | 6.103 | 0.3712 | 2.596 | 4.52 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.57 | **4.525** | 6.195 | 0.6519 | 0.999 | 4.53 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 16.42 | **4.588** | 6.059 | -0.0335 | 1.186 | 4.59 / — |
| `OPENAQ_225639` | City Hall, Narathiwat | ภาคใต้ | 259 | 12.05 | 14.97 | **4.594** | 5.667 | -0.0964 | 2.922 | 4.59 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.74 | **4.597** | 5.998 | 0.7046 | -0.596 | 4.60 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.14 | **4.631** | 6.218 | 0.7772 | -0.440 | 4.63 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 60.03 | **30.595** | 52.007 | 0.6638 | -17.204 | 30.59 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 36.82 | **19.895** | 37.936 | 0.5563 | -9.454 | 19.89 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 45.13 | **17.260** | 37.686 | 0.7188 | -6.681 | 17.26 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 34.53 | **15.270** | 28.886 | 0.2600 | 12.746 | 15.27 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 48.14 | **15.193** | 22.944 | 0.6562 | 10.400 | 15.19 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 47.69 | **14.508** | 22.446 | 0.7498 | -3.374 | 14.51 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 41.36 | **14.367** | 26.907 | 0.7706 | -9.872 | 14.37 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.62 | **13.032** | 22.263 | 0.4562 | -8.130 | 13.03 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.66 | **12.376** | 17.205 | 0.3914 | 6.031 | 12.38 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.82 | **11.098** | 18.443 | 0.4257 | 8.511 | 11.10 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 40.22 | **10.443** | 13.200 | -1.4240 | 10.399 | 10.44 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 24.55 | **10.347** | 20.858 | 0.6795 | -3.168 | 10.35 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.94 | **10.041** | 14.002 | 0.7287 | 4.474 | 10.04 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 27.61 | **9.826** | 11.750 | 0.1456 | 8.290 | 9.83 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 38.46 | **9.599** | 11.178 | -0.4487 | 8.301 | 9.60 / — |

## [v2] `st_sat_gnn` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.069** | Mean Station MAE: **6.846** | Median Station RMSE: **8.166**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 13.71 | **3.845** | 4.812 | 0.1162 | 1.481 | 3.77 / 5.22 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.21 | **3.873** | 5.254 | 0.6569 | 1.780 | 3.73 / 4.03 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.67 | **4.156** | 5.064 | -0.1637 | 2.212 | 4.11 / 4.20 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.57 | **4.398** | 6.411 | 0.4130 | -0.069 | 4.30 / 4.50 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.99 | **4.414** | 5.955 | 0.5413 | 1.038 | 4.28 / 4.55 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.80 | **4.440** | 5.961 | 0.3532 | 2.298 | 4.52 / 4.36 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 366 | 13.98 | 16.19 | **4.530** | 6.270 | 0.1242 | 2.210 | 4.50 / 4.72 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 14.99 | **4.575** | 6.025 | -0.4990 | 2.698 | 4.50 / 5.66 |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 897 | 10.94 | 14.64 | **4.648** | 5.649 | -0.5483 | 3.703 | 4.25 / 5.10 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 25.20 | **4.657** | 6.360 | 0.6393 | 1.511 | 4.53 / 4.79 |
| `OPENAQ_225639` | City Hall, Narathiwat | ภาคใต้ | 275 | 12.36 | 14.97 | **4.662** | 5.871 | -0.0307 | 2.610 | 4.59 / 5.77 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.99 | **4.701** | 6.372 | 0.5818 | 2.404 | 4.67 / 4.73 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.58 | **4.714** | 6.157 | 0.6898 | -0.782 | 4.60 / 4.83 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 935 | 10.99 | 14.87 | **4.731** | 5.899 | -0.8502 | 3.874 | 4.38 / 5.09 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 26.03 | **4.757** | 6.169 | 0.7353 | 1.902 | 4.80 / 4.71 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 59.27 | **33.829** | 57.394 | 0.5900 | -18.078 | 30.59 / 37.06 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 38.81 | **20.703** | 38.084 | 0.5591 | -8.261 | 19.89 / 21.53 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.23 | **18.348** | 40.865 | 0.6684 | -7.261 | 17.26 / 19.46 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 47.87 | **14.910** | 23.473 | 0.7284 | -3.715 | 14.51 / 15.33 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 47.28 | **14.866** | 23.081 | 0.6508 | 9.670 | 15.19 / 14.54 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.10 | **14.524** | 27.346 | 0.7630 | -9.076 | 14.37 / 14.68 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.51 | **14.450** | 26.939 | 0.3616 | 11.451 | 15.27 / 13.61 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.15 | **12.903** | 21.928 | 0.4712 | -7.486 | 13.03 / 12.78 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 39.37 | **11.910** | 19.455 | 0.3703 | 9.786 | 11.10 / 12.77 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.04 | **11.906** | 16.534 | 0.4403 | 5.385 | 12.38 / 11.42 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.64 | **11.516** | 12.769 | -2.0890 | 10.897 | 12.37 / 10.62 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.09 | **10.757** | 15.017 | 0.6855 | 5.657 | 10.04 / 11.49 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.16 | **10.741** | 20.909 | 0.6906 | -3.101 | 10.35 / 11.14 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.85 | **10.514** | 12.839 | -1.2322 | 10.225 | 10.44 / 10.59 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 27.96 | **10.139** | 12.109 | 0.0930 | 8.686 | 9.83 / 10.46 |

## [v2] `st_sat_gnn` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.173** | Mean Station MAE: **7.059** | Median Station RMSE: **8.366**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.90 | **4.025** | 5.311 | 0.6452 | 2.475 | — / 4.03 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.23 | **4.199** | 5.022 | -0.1682 | 2.769 | — / 4.20 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.35 | **4.359** | 5.811 | 0.3308 | 1.991 | — / 4.36 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.62 | **4.497** | 6.551 | 0.3814 | -0.078 | — / 4.50 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.94 | **4.547** | 6.247 | 0.4927 | 1.043 | — / 4.55 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 26.11 | **4.712** | 6.141 | 0.7380 | 1.969 | — / 4.71 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 19.62 | **4.720** | 6.761 | 0.7453 | 0.509 | — / 4.72 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 54 | 19.07 | 18.99 | **4.724** | 8.509 | -0.0929 | -0.084 | — / 4.72 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 22.46 | **4.733** | 6.435 | 0.5733 | 2.877 | — / 4.73 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 19.56 | **4.751** | 6.482 | 0.5020 | 2.326 | — / 4.75 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.86 | **4.795** | 6.529 | 0.6265 | 2.046 | — / 4.79 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.64 | **4.807** | 6.491 | 0.6100 | 2.162 | — / 4.81 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.91 | **4.812** | 6.467 | 0.7170 | 1.179 | — / 4.81 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.41 | **4.830** | 6.313 | 0.6751 | -0.969 | — / 4.83 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 21.18 | **4.875** | 6.548 | 0.5523 | 3.036 | — / 4.88 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 58.51 | **37.063** | 62.317 | 0.5161 | -18.952 | — / 37.06 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 40.84 | **21.527** | 38.234 | 0.5617 | -7.045 | — / 21.53 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 43.31 | **19.460** | 43.874 | 0.6168 | -7.852 | — / 19.46 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 48.05 | **15.329** | 24.497 | 0.7065 | -4.069 | — / 15.33 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 42.86 | **14.682** | 27.782 | 0.7554 | -8.274 | — / 14.68 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 46.40 | **14.535** | 23.218 | 0.6453 | 8.930 | — / 14.54 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 32.47 | **13.611** | 24.792 | 0.4636 | 10.128 | — / 13.61 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.68 | **12.776** | 21.592 | 0.4862 | -6.847 | — / 12.78 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 40.99 | **12.766** | 20.468 | 0.3134 | 11.131 | — / 12.77 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 43.27 | **11.488** | 15.988 | 0.6405 | 6.865 | — / 11.49 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.41 | **11.423** | 15.815 | 0.4901 | 4.721 | — / 11.42 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.78 | **11.145** | 20.962 | 0.7010 | -3.033 | — / 11.14 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 39.46 | **10.590** | 12.434 | -1.0367 | 10.036 | — / 10.59 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.31 | **10.456** | 12.463 | 0.0396 | 9.087 | — / 10.46 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.41 | **10.102** | 15.072 | 0.7586 | 6.865 | — / 10.10 |

## [v2] `st_sat_gnn` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.054** | Mean Station MAE: **6.770** | Median Station RMSE: **8.081**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.62 | **3.857** | 5.022 | 0.6866 | 2.184 | 3.89 / 3.82 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 14.56 | **4.016** | 5.434 | -0.2191 | 2.268 | 4.06 / 3.29 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.31 | **4.064** | 5.574 | 0.5981 | 0.357 | 3.95 / 4.18 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.45 | **4.113** | 5.516 | 0.4461 | 1.951 | 4.16 / 4.07 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 14.46 | **4.127** | 5.082 | 0.0143 | 2.230 | 4.07 / 5.26 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.61 | **4.158** | 5.601 | 0.7203 | 0.922 | 4.11 / 4.21 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.64 | **4.324** | 5.709 | 0.7333 | 0.284 | 4.35 / 4.30 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.63 | **4.356** | 5.884 | 0.5369 | 3.010 | 4.23 / 4.48 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.86 | **4.506** | 6.395 | 0.4159 | -0.777 | 4.51 / 4.50 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 26.01 | **4.512** | 5.895 | 0.7583 | 1.881 | 4.58 / 4.44 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.17 | **4.579** | 6.315 | 0.6561 | -0.027 | 4.58 / 4.57 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 26.64 | **4.606** | 6.266 | 0.7716 | 0.165 | 4.61 / 4.61 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 25.28 | **4.637** | 6.226 | 0.7366 | 1.578 | 4.68 / 4.60 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 23.15 | **4.645** | 6.307 | 0.6923 | 0.930 | 4.64 / 4.65 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.62 | **4.675** | 6.881 | 0.7750 | 1.027 | 4.56 / 4.79 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.15 | **35.003** | 61.067 | 0.5359 | -23.202 | 34.47 / 35.53 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.62 | **21.952** | 40.960 | 0.4900 | -10.447 | 21.32 / 22.59 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 42.86 | **18.680** | 41.111 | 0.6644 | -8.632 | 18.28 / 19.09 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.62 | **15.878** | 25.373 | 0.6827 | -6.958 | 15.25 / 16.53 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.64 | **14.991** | 27.192 | 0.7657 | -9.539 | 14.83 / 15.15 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.49 | **13.347** | 22.666 | 0.4351 | -7.145 | 13.34 / 13.35 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.09 | **12.556** | 23.369 | 0.5196 | 9.033 | 12.42 / 12.69 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 44.18 | **12.367** | 19.496 | 0.7509 | 6.575 | 12.52 / 12.22 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 41.72 | **11.966** | 13.926 | -1.2299 | 11.742 | 12.00 / 11.93 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.32 | **11.666** | 16.359 | 0.4521 | 4.664 | 11.62 / 11.71 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.54 | **11.390** | 17.892 | 0.4674 | 8.965 | 11.45 / 11.33 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.00 | **11.171** | 21.898 | 0.6607 | -4.258 | 10.75 / 11.60 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.81 | **10.440** | 12.192 | -1.0128 | 10.180 | 10.23 / 10.67 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.47 | **10.436** | 14.497 | 0.7069 | 5.031 | 10.40 / 10.48 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.05 | **9.853** | 12.286 | -0.3883 | -9.243 | 10.36 / 9.35 |

## [v2] `st_sat_gnn` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.804** | Mean Station MAE: **6.590** | Median Station RMSE: **7.916**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.06 | **3.810** | 5.334 | 0.6338 | -0.948 | 3.81 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.11 | **3.905** | 5.510 | 0.5929 | 1.357 | 3.90 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.17 | **3.910** | 5.512 | 0.5873 | 1.069 | 3.91 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 13.96 | **3.945** | 5.615 | -0.3607 | 1.860 | 3.94 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.33 | **3.946** | 5.481 | 0.4929 | 0.690 | 3.95 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 21.77 | **3.966** | 5.490 | 0.7305 | 0.915 | 3.97 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.68 | **4.032** | 5.662 | 0.6175 | 1.113 | 4.03 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.36 | **4.116** | 5.981 | 0.4681 | 2.180 | 4.12 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.06 | **4.119** | 5.692 | 0.6480 | 0.821 | 4.12 / — |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 478 | 17.08 | 18.46 | **4.124** | 5.453 | 0.6755 | 1.381 | 4.12 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.59 | **4.194** | 5.717 | 0.6530 | 1.377 | 4.19 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.16 | **4.285** | 6.445 | 0.6249 | 0.565 | 4.29 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.66 | **4.287** | 6.158 | 0.6427 | -0.050 | 4.29 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 20.16 | **4.306** | 6.015 | 0.6276 | 0.571 | 4.31 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.66 | **4.307** | 5.299 | 0.5455 | 2.676 | 4.31 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 56.77 | **30.420** | 54.154 | 0.6355 | -20.470 | 30.42 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 32.71 | **21.731** | 41.582 | 0.4670 | -13.564 | 21.73 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 39.70 | **21.517** | 47.275 | 0.5574 | -12.110 | 21.52 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.14 | **18.220** | 32.078 | 0.6739 | -11.085 | 18.22 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.00 | **14.668** | 23.923 | 0.7158 | -6.066 | 14.67 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.58 | **12.903** | 22.191 | 0.4597 | -9.165 | 12.90 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 42.96 | **12.434** | 19.635 | 0.7482 | 5.215 | 12.43 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 29.29 | **12.005** | 21.870 | 0.5759 | 7.504 | 12.01 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 26.85 | **11.603** | 16.451 | 0.4436 | 4.218 | 11.60 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.83 | **11.017** | 13.600 | -8.3762 | 10.614 | 11.02 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 28.14 | **10.484** | 15.656 | 0.4532 | -1.387 | 10.48 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 23.27 | **10.290** | 21.708 | 0.6528 | -4.441 | 10.29 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 39.08 | **10.201** | 12.409 | -0.7852 | 8.918 | 10.20 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 30.96 | **9.896** | 13.295 | -0.0284 | -5.764 | 9.90 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.60 | **9.845** | 15.164 | 0.7236 | -2.256 | 9.85 / — |

## [v2] `st_sat_gnn` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.902** | Mean Station MAE: **6.648** | Median Station RMSE: **7.911**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.55 | **3.794** | 5.338 | 0.5980 | 1.339 | 3.91 / 3.66 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.28 | **3.849** | 5.300 | 0.6243 | 1.665 | 3.90 / 3.79 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.17 | **3.877** | 5.375 | 0.6263 | -0.780 | 3.81 / 3.94 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 14.09 | **4.021** | 5.722 | -0.3520 | 1.794 | 3.94 / 5.18 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.93 | **4.038** | 5.420 | 0.4652 | 1.423 | 3.95 / 4.13 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.34 | **4.048** | 5.713 | 0.5138 | 2.207 | 4.12 / 3.98 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.31 | **4.088** | 5.599 | 0.6597 | 1.102 | 4.12 / 4.06 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.69 | **4.142** | 5.546 | 0.6760 | 1.508 | 4.19 / 4.09 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.61 | **4.146** | 5.499 | 0.6706 | 1.604 | 4.12 / 4.17 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.45 | **4.272** | 5.856 | 0.5747 | 1.933 | 4.03 / 4.53 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.32 | **4.275** | 6.157 | 0.6535 | 0.785 | 4.29 / 4.26 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.72 | **4.281** | 6.036 | 0.6751 | 0.034 | 4.35 / 4.21 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.70 | **4.284** | 6.042 | 0.6597 | 0.241 | 4.29 / 4.28 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.67 | **4.326** | 5.762 | 0.6955 | 1.935 | 3.97 / 4.70 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.32 | **4.339** | 6.000 | 0.5909 | 1.003 | 4.32 / 4.36 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.77 | **30.359** | 53.697 | 0.6412 | -19.572 | 30.42 / 30.30 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.87 | **22.406** | 42.097 | 0.4613 | -13.204 | 21.73 / 23.09 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.40 | **22.005** | 47.891 | 0.5446 | -11.088 | 21.52 / 22.50 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.09 | **17.600** | 30.732 | 0.7007 | -10.094 | 18.22 / 16.98 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.54 | **15.639** | 25.180 | 0.6875 | -6.046 | 14.67 / 16.65 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 25.82 | **12.581** | 21.558 | 0.4889 | -8.823 | 12.90 / 12.26 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 29.45 | **12.126** | 22.771 | 0.5439 | 7.386 | 12.01 / 12.25 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.05 | **12.123** | 19.832 | 0.7422 | 4.443 | 12.43 / 11.81 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.69 | **11.500** | 16.308 | 0.4555 | 4.032 | 11.60 / 11.39 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 28.87 | **10.633** | 15.824 | 0.4428 | -0.554 | 10.48 / 10.78 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 21.14 | **10.220** | 12.703 | -7.1099 | 9.792 | 11.02 / 9.42 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.22 | **10.210** | 20.791 | 0.6941 | -4.038 | 10.29 / 10.13 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.44 | **10.112** | 12.812 | -0.5095 | -8.849 | 11.08 / 9.15 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.32 | **10.033** | 15.476 | 0.7138 | -2.718 | 9.85 / 10.22 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 27.04 | **10.014** | 12.656 | 0.0091 | 7.769 | 9.18 / 10.86 |

## [v2] `st_sat_gnn` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.891** | Mean Station MAE: **6.697** | Median Station RMSE: **7.828**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 18.00 | **3.660** | 5.127 | 0.6114 | 1.651 | — / 3.66 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.46 | **3.792** | 5.079 | 0.6558 | 1.978 | — / 3.79 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.28 | **3.944** | 5.417 | 0.6185 | -0.610 | — / 3.94 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.33 | **3.977** | 5.416 | 0.5623 | 2.236 | — / 3.98 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.55 | **4.057** | 5.503 | 0.6714 | 1.384 | — / 4.06 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.79 | **4.090** | 5.367 | 0.6992 | 1.641 | — / 4.09 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 24.30 | **4.128** | 5.452 | 0.7935 | 0.161 | — / 4.13 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.54 | **4.134** | 5.358 | 0.4312 | 2.179 | — / 4.13 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.19 | **4.147** | 5.636 | 0.6005 | 1.761 | — / 4.15 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 466 | 16.92 | 18.75 | **4.169** | 5.546 | 0.6656 | 1.833 | — / 4.17 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 22.46 | **4.191** | 5.528 | 0.7295 | 0.968 | — / 4.19 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.75 | **4.213** | 5.765 | 0.7087 | -0.065 | — / 4.21 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 22.91 | **4.233** | 5.987 | 0.6409 | 0.469 | — / 4.23 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.49 | **4.265** | 5.848 | 0.6834 | 1.009 | — / 4.26 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.75 | **4.281** | 5.922 | 0.6763 | 0.538 | — / 4.28 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 58.78 | **30.298** | 53.235 | 0.6469 | -18.674 | — / 30.30 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 35.05 | **23.094** | 42.616 | 0.4555 | -12.838 | — / 23.09 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 41.12 | **22.504** | 48.512 | 0.5315 | -10.044 | — / 22.50 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 42.03 | **16.976** | 29.314 | 0.7277 | -9.096 | — / 16.98 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.09 | **16.650** | 26.425 | 0.6585 | -6.026 | — / 16.65 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.05 | **12.262** | 20.913 | 0.5180 | -8.483 | — / 12.26 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 29.60 | **12.249** | 23.655 | 0.5117 | 7.265 | — / 12.25 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.13 | **11.807** | 20.029 | 0.7360 | 3.660 | — / 11.81 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 26.53 | **11.394** | 16.158 | 0.4678 | 3.842 | — / 11.39 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.10 | **10.864** | 13.592 | -0.1424 | 8.876 | — / 10.86 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 29.60 | **10.783** | 15.993 | 0.4323 | 0.288 | — / 10.78 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 38.90 | **10.340** | 14.799 | 0.6920 | 2.498 | — / 10.34 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 27.03 | **10.222** | 15.783 | 0.7039 | -3.183 | — / 10.22 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 38.44 | **10.140** | 11.651 | -0.7884 | 9.010 | — / 10.14 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.19 | **10.129** | 19.810 | 0.7330 | -3.626 | — / 10.13 |

## [v2] `st_sat_gnn` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.754** | Mean Station MAE: **6.676** | Median Station RMSE: **8.011**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 13.33 | **3.491** | 4.334 | 0.6137 | 2.819 | 3.46 / 3.53 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.52 | **3.666** | 5.096 | 0.6641 | -0.428 | 3.62 / 3.71 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.79 | **3.748** | 5.221 | 0.5038 | 0.291 | 3.90 / 3.60 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.92 | **3.810** | 5.276 | 0.6072 | 1.701 | 4.00 / 3.59 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.42 | **3.899** | 5.296 | 0.6249 | 1.803 | 3.95 / 3.85 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.39 | **4.092** | 5.559 | 0.5398 | 2.248 | 4.12 / 4.06 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.42 | **4.112** | 5.488 | 0.6257 | 1.988 | 4.08 / 4.15 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.24 | **4.174** | 5.644 | 0.6542 | 1.031 | 4.25 / 4.09 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.75 | **4.198** | 6.008 | 0.5479 | 0.382 | 4.18 / 4.22 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.28 | **4.198** | 5.849 | 0.6112 | 0.958 | 4.22 / 4.17 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.49 | **4.223** | 5.173 | 0.5569 | 2.523 | 4.33 / 4.12 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.90 | **4.243** | 5.858 | 0.5744 | 1.390 | 4.28 / 4.20 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.59 | **4.286** | 5.921 | 0.6389 | 1.010 | 4.24 / 4.33 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.18 | **4.356** | 6.152 | 0.6246 | 0.616 | 4.31 / 4.41 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.89 | **4.358** | 5.689 | 0.6474 | 1.888 | 4.38 / 4.33 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.05 | **34.019** | 61.126 | 0.5350 | -25.292 | 33.74 / 34.30 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.77 | **22.242** | 41.905 | 0.4662 | -13.299 | 21.70 / 22.79 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.21 | **21.438** | 47.833 | 0.5457 | -10.282 | 21.37 / 21.51 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.11 | **18.021** | 32.139 | 0.6727 | -10.073 | 17.91 / 18.14 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.69 | **15.222** | 23.831 | 0.7201 | -4.892 | 14.57 / 15.90 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 39.79 | **12.861** | 21.888 | 0.6860 | 2.186 | 13.09 / 12.63 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 25.29 | **12.708** | 21.883 | 0.4734 | -9.348 | 12.78 / 12.64 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.66 | **11.755** | 16.343 | 0.4532 | 5.006 | 11.61 / 11.91 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.33 | **11.568** | 13.844 | -0.1856 | 10.064 | 11.29 / 11.85 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.71 | **11.374** | 13.261 | -1.3811 | 10.083 | 11.12 / 11.65 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.00 | **10.908** | 21.831 | 0.6627 | -4.258 | 10.51 / 11.31 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.38 | **10.846** | 19.479 | 0.6662 | 6.320 | 10.49 / 11.21 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.47 | **10.614** | 13.085 | -0.5746 | -9.819 | 10.99 / 10.24 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 29.54 | **10.254** | 14.893 | 0.5064 | 0.115 | 10.21 / 10.30 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.01 | **10.104** | 15.284 | 0.7208 | -3.021 | 9.90 / 10.31 |

## [v2] `vsn_tcn_patch` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.879** | Mean Station MAE: **6.740** | Median Station RMSE: **7.843**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 21.87 | **3.741** | 5.213 | 0.7571 | 1.020 | 3.74 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.17 | **4.035** | 5.369 | 0.6135 | 2.424 | 4.04 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.16 | **4.108** | 5.538 | 0.7110 | -0.547 | 4.11 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.98 | **4.147** | 5.553 | 0.6032 | 0.970 | 4.15 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.84 | **4.171** | 5.519 | 0.6914 | 1.157 | 4.17 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.54 | **4.233** | 6.182 | 0.5306 | 2.094 | 4.23 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 24.65 | **4.268** | 5.371 | 0.7991 | 0.529 | 4.27 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.69 | **4.268** | 5.630 | 0.7397 | 0.355 | 4.27 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.72 | **4.323** | 6.445 | 0.3822 | 2.536 | 4.32 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.86 | **4.334** | 6.074 | 0.6668 | 1.265 | 4.33 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.63 | **4.362** | 5.643 | 0.6618 | 2.417 | 4.36 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.43 | **4.363** | 5.756 | 0.6743 | 0.746 | 4.36 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.90 | **4.372** | 5.861 | 0.6883 | 1.335 | 4.37 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.78 | **4.376** | 5.765 | 0.5487 | 2.680 | 4.38 / — |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 312 | 13.10 | 15.58 | **4.391** | 5.780 | 0.0701 | 2.481 | 4.39 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.57 | **30.651** | 54.429 | 0.6317 | -18.663 | 30.65 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 34.01 | **19.196** | 38.045 | 0.5538 | -12.265 | 19.20 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 46.80 | **17.599** | 37.633 | 0.7196 | -5.021 | 17.60 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 28.14 | **16.950** | 17.749 | -14.9700 | 16.928 | 16.95 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 41.13 | **15.280** | 28.856 | 0.7361 | -10.101 | 15.28 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 44.91 | **14.869** | 23.158 | 0.7336 | -6.152 | 14.87 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 48.66 | **14.152** | 21.206 | 0.7063 | 10.913 | 14.15 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 43.72 | **13.950** | 15.654 | -1.8410 | 13.555 | 13.95 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.31 | **13.403** | 18.438 | 0.3010 | 6.673 | 13.40 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.62 | **12.878** | 21.562 | 0.4898 | -7.129 | 12.88 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 30.28 | **11.877** | 21.612 | 0.5858 | 8.488 | 11.88 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 38.15 | **11.720** | 19.733 | 0.3426 | 8.843 | 11.72 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 25.05 | **11.105** | 21.015 | 0.6746 | -2.663 | 11.11 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 42.70 | **10.394** | 13.911 | 0.7322 | 6.244 | 10.39 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 24.57 | **10.045** | 11.928 | -3.0051 | 9.343 | 10.04 / — |

## [v2] `vsn_tcn_patch` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.043** | Mean Station MAE: **6.907** | Median Station RMSE: **8.208**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.39 | **4.070** | 5.733 | 0.6986 | 1.658 | 3.74 / 4.42 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.41 | **4.087** | 5.928 | 0.5633 | 1.979 | 4.23 / 3.94 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.25 | **4.296** | 5.819 | 0.5620 | 1.299 | 4.15 / 4.45 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.44 | **4.350** | 6.117 | 0.4656 | -1.199 | 4.51 / 4.18 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.29 | **4.423** | 6.073 | 0.6562 | 0.831 | 4.11 / 4.75 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 24.05 | **4.444** | 5.935 | 0.7118 | 0.694 | 4.27 / 4.62 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.99 | **4.475** | 6.557 | 0.3596 | 2.849 | 4.32 / 4.63 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.28 | **4.481** | 6.049 | 0.7513 | 0.573 | 4.44 / 4.53 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.61 | **4.482** | 6.037 | 0.5125 | 2.996 | 4.04 / 4.94 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 366 | 13.98 | 16.31 | **4.504** | 6.159 | 0.1549 | 2.334 | 4.39 / 5.15 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.41 | **4.530** | 5.733 | 0.7714 | 1.283 | 4.27 / 4.80 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 25.22 | **4.564** | 6.121 | 0.6659 | 1.537 | 4.37 / 4.76 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 21.55 | **4.620** | 6.343 | 0.5897 | 1.942 | 4.17 / 5.08 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 21.09 | **4.671** | 6.163 | 0.6000 | 2.913 | 4.36 / 4.99 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.63 | **4.700** | 6.508 | 0.6128 | 2.091 | 4.33 / 5.07 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.86 | **32.862** | 59.188 | 0.5640 | -22.489 | 30.65 / 35.07 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.46 | **21.581** | 41.155 | 0.4851 | -13.615 | 19.20 / 24.01 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 43.04 | **19.006** | 41.364 | 0.6603 | -8.449 | 17.60 / 20.44 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 28.16 | **16.836** | 17.712 | -14.7670 | 16.814 | 16.95 / 16.72 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.10 | **16.174** | 30.790 | 0.6996 | -11.078 | 15.28 / 17.07 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.89 | **15.703** | 25.320 | 0.6840 | -7.694 | 14.87 / 16.57 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 46.17 | **13.007** | 20.102 | 0.7351 | 8.562 | 14.15 / 11.85 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.59 | **12.836** | 21.527 | 0.4904 | -7.051 | 12.88 / 12.79 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.54 | **12.662** | 17.367 | 0.3825 | 5.882 | 13.40 / 11.90 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.49 | **11.897** | 21.992 | 0.5745 | 8.428 | 11.88 / 11.92 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.45 | **11.451** | 22.468 | 0.6428 | -3.809 | 11.11 / 11.80 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.23 | **10.945** | 18.296 | 0.4430 | 7.657 | 11.72 / 10.13 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.19 | **10.848** | 12.879 | -0.9072 | 10.216 | 13.95 / 7.71 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.41 | **10.538** | 11.742 | -1.6123 | 9.675 | 11.82 / 9.20 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.11 | **10.100** | 13.681 | 0.7389 | 4.678 | 10.39 / 9.80 |

## [v2] `vsn_tcn_patch` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.188** | Mean Station MAE: **7.068** | Median Station RMSE: **8.294**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.29 | **3.937** | 5.657 | 0.5975 | 1.862 | — / 3.94 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.66 | **4.177** | 5.992 | 0.4826 | -1.043 | — / 4.18 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.94 | **4.416** | 6.233 | 0.6335 | 2.329 | — / 4.42 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 19.52 | **4.446** | 6.077 | 0.5199 | 1.632 | — / 4.45 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.67 | **4.525** | 6.155 | 0.7437 | 0.944 | — / 4.53 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 18.55 | **4.535** | 5.877 | 0.3156 | 3.193 | — / 4.54 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 472 | 21.59 | 22.76 | **4.609** | 7.034 | 0.7648 | 1.171 | — / 4.61 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 24.41 | **4.621** | 6.228 | 0.6839 | 1.035 | — / 4.62 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 25.53 | **4.627** | 6.270 | 0.7691 | -0.832 | — / 4.63 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 21.27 | **4.634** | 6.673 | 0.3355 | 3.179 | — / 4.63 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.31 | **4.637** | 6.319 | 0.7775 | 1.193 | — / 4.64 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.96 | **4.745** | 6.648 | 0.4284 | 1.503 | — / 4.75 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 24.45 | **4.745** | 6.575 | 0.6009 | 2.238 | — / 4.75 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 25.56 | **4.765** | 6.382 | 0.6431 | 1.749 | — / 4.76 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 488 | 22.32 | 23.57 | **4.793** | 6.488 | 0.6779 | 1.246 | — / 4.79 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 51.14 | **35.072** | 63.592 | 0.4961 | -26.315 | — / 35.07 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 32.89 | **24.010** | 44.098 | 0.4169 | -14.991 | — / 24.01 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.21 | **20.442** | 44.854 | 0.5994 | -11.949 | — / 20.44 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 39.07 | **17.073** | 32.621 | 0.6628 | -12.060 | — / 17.07 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 28.18 | **16.721** | 17.675 | -14.5941 | 16.699 | — / 16.72 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.82 | **16.571** | 27.391 | 0.6330 | -9.301 | — / 16.57 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.56 | **12.793** | 21.492 | 0.4910 | -6.974 | — / 12.79 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 41.39 | **12.214** | 13.364 | -1.3528 | 11.965 | — / 12.21 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.70 | **11.917** | 22.374 | 0.5631 | 8.367 | — / 11.92 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.75 | **11.900** | 16.192 | 0.4656 | 5.069 | — / 11.90 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 43.64 | **11.845** | 18.917 | 0.7645 | 6.177 | — / 11.85 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.83 | **11.805** | 23.862 | 0.6125 | -4.980 | — / 11.80 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.42 | **10.662** | 13.214 | -0.0797 | 9.194 | — / 10.66 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 36.27 | **10.127** | 16.648 | 0.5457 | 6.406 | — / 10.13 |
| `OPENAQ_225609` | Nakhonsawan Irrigation Project | ภาคกลางและตะวันตก | 132 | 34.16 | 32.96 | **10.007** | 12.993 | 0.4506 | -1.199 | — / 10.01 |

## [v2] `vsn_tcn_patch` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.160** | Mean Station MAE: **7.134** | Median Station RMSE: **8.356**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.63 | **4.287** | 5.824 | 0.5612 | 0.679 | 4.30 / 4.28 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.85 | **4.429** | 6.119 | 0.3184 | 2.349 | 4.55 / 4.30 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.66 | **4.487** | 6.068 | 0.5075 | 3.046 | 4.43 / 4.54 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.84 | **4.488** | 6.019 | 0.6269 | 2.255 | 4.54 / 4.44 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.53 | **4.497** | 5.817 | 0.3411 | 2.578 | 4.45 / 4.55 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.87 | **4.638** | 6.040 | 0.7015 | 0.513 | 4.68 / 4.59 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.67 | **4.646** | 6.903 | 0.7735 | 1.067 | 4.60 / 4.69 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.94 | **4.684** | 6.606 | 0.4577 | 3.501 | 4.69 / 4.67 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 20.71 | **4.707** | 6.538 | 0.7635 | 1.606 | 4.77 / 4.64 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 25.58 | **4.745** | 6.490 | 0.6244 | 1.890 | 4.72 / 4.77 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.86 | **4.787** | 6.655 | 0.5938 | 3.126 | 4.67 / 4.91 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 18.22 | **4.806** | 6.125 | 0.3788 | 3.253 | 4.74 / 4.87 |
| `OPENAQ_225638` | Samyan Mitrtown | ภาคกลางและตะวันตก | 970 | 26.52 | 25.85 | **4.830** | 6.931 | 0.7367 | -0.662 | 4.86 / 4.80 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.79 | **4.830** | 6.404 | 0.7213 | 1.088 | 4.92 / 4.74 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 902 | 20.65 | 22.38 | **4.844** | 6.436 | 0.6561 | 1.727 | 4.94 / 4.75 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.96 | **31.917** | 57.244 | 0.5922 | -22.388 | 31.74 / 32.09 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.06 | **19.747** | 37.767 | 0.5664 | -11.011 | 19.37 / 20.13 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 43.89 | **18.215** | 39.751 | 0.6863 | -7.603 | 18.01 / 18.42 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 28.27 | **16.929** | 18.477 | -16.1573 | 16.920 | 17.02 / 16.84 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.80 | **16.680** | 31.027 | 0.6949 | -10.380 | 16.31 / 17.05 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 47.40 | **14.988** | 23.668 | 0.7239 | -4.180 | 14.57 / 15.42 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 48.93 | **14.828** | 21.420 | 0.6992 | 11.324 | 15.02 / 14.64 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 41.48 | **13.354** | 21.215 | 0.2512 | 11.901 | 13.53 / 13.17 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.88 | **12.721** | 21.165 | 0.5074 | -6.761 | 12.75 / 12.69 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.70 | **12.614** | 17.435 | 0.3776 | 6.043 | 12.66 / 12.56 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.19 | **12.070** | 20.728 | 0.6220 | 8.125 | 12.00 / 12.14 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.37 | **11.921** | 13.034 | -2.2186 | 10.635 | 11.78 / 12.07 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 41.04 | **11.896** | 13.617 | -1.5109 | 11.415 | 11.54 / 12.28 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.34 | **11.447** | 23.168 | 0.6202 | -3.920 | 11.02 / 11.88 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 951 | 11.77 | 22.70 | **11.230** | 12.456 | -5.7899 | 10.925 | 11.50 / 10.96 |

## [v2] `vsn_tcn_patch` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.727** | Mean Station MAE: **6.590** | Median Station RMSE: **7.795**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 12.99 | **3.248** | 4.005 | 0.6557 | 2.483 | 3.25 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 18.58 | **3.409** | 4.932 | 0.6383 | 0.399 | 3.41 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.65 | **3.752** | 5.030 | 0.6744 | 0.646 | 3.75 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.15 | **3.755** | 5.175 | 0.6409 | 1.403 | 3.75 / — |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 484 | 18.93 | 20.88 | **3.769** | 5.309 | 0.6378 | 1.950 | 3.77 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.86 | **3.789** | 5.305 | 0.6178 | 1.763 | 3.79 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.22 | **3.880** | 5.397 | 0.6837 | 0.979 | 3.88 / — |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 478 | 17.08 | 18.64 | **3.977** | 5.339 | 0.6889 | 1.559 | 3.98 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 22.95 | **3.984** | 6.185 | 0.6545 | 0.361 | 3.98 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 12.68 | **3.992** | 5.624 | -0.5079 | 1.662 | 3.99 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 21.73 | **4.048** | 5.671 | 0.7125 | 0.879 | 4.05 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.77 | **4.078** | 5.943 | 0.6784 | 0.151 | 4.08 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.11 | **4.140** | 5.785 | 0.6847 | -0.594 | 4.14 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 24.34 | **4.163** | 5.998 | 0.6736 | 0.770 | 4.16 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.86 | **4.171** | 5.678 | 0.6576 | 1.646 | 4.17 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 53.71 | **31.455** | 57.585 | 0.5878 | -23.529 | 31.45 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 34.23 | **23.336** | 42.123 | 0.4530 | -12.042 | 23.34 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 41.92 | **18.692** | 42.694 | 0.6391 | -9.891 | 18.69 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 42.36 | **17.391** | 30.418 | 0.7068 | -8.874 | 17.39 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 45.49 | **15.454** | 17.754 | -2.6545 | 15.328 | 15.45 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.32 | **14.131** | 22.100 | 0.7574 | -5.742 | 14.13 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.27 | **13.126** | 18.074 | 0.3284 | 6.634 | 13.13 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.59 | **13.099** | 23.238 | 0.4074 | -9.152 | 13.10 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 24.07 | **13.071** | 14.486 | -9.6375 | 12.861 | 13.07 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 24.55 | **12.465** | 17.012 | -11.8678 | 10.107 | 12.46 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 29.41 | **11.812** | 19.967 | 0.6464 | 7.625 | 11.81 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 38.17 | **11.462** | 18.408 | 0.7787 | 0.426 | 11.46 / — |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 206 | 15.98 | 25.62 | **11.289** | 13.306 | -3.4180 | 9.640 | 11.29 / — |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 49 | 29.82 | 38.68 | **11.110** | 13.130 | -1.3981 | 8.864 | 11.11 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 23.07 | **10.910** | 22.589 | 0.6241 | -4.651 | 10.91 / — |

## [v2] `vsn_tcn_patch` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.748** | Mean Station MAE: **6.642** | Median Station RMSE: **7.828**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 13.48 | **3.546** | 4.266 | 0.6257 | 2.962 | 3.25 / 3.88 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.54 | **3.642** | 5.045 | 0.6209 | 1.403 | 3.41 / 3.89 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.97 | **3.691** | 5.076 | 0.6365 | 1.758 | 3.79 / 3.58 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.59 | **3.775** | 5.152 | 0.6567 | -0.356 | 3.75 / 3.80 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.25 | **3.793** | 5.261 | 0.6299 | 1.630 | 3.75 / 3.83 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.27 | **3.930** | 5.463 | 0.6760 | 1.062 | 3.88 / 3.98 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.49 | **4.060** | 6.078 | 0.6623 | 0.956 | 3.98 / 4.14 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.25 | **4.064** | 5.428 | 0.4638 | 1.745 | 4.46 / 3.65 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.66 | **4.074** | 5.681 | 0.6992 | 0.194 | 4.14 / 4.01 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.89 | **4.095** | 5.703 | 0.5958 | 1.450 | 4.65 / 3.53 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.66 | **4.098** | 5.616 | 0.6679 | 1.474 | 4.17 / 4.02 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.86 | **4.109** | 5.958 | 0.6762 | 0.206 | 4.08 / 4.14 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.02 | **4.140** | 5.901 | 0.5682 | 1.507 | 4.28 / 3.99 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.47 | **4.140** | 5.216 | 0.5496 | 2.498 | 4.22 / 4.07 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.00 | **4.163** | 5.812 | 0.6161 | 0.681 | 4.47 / 3.86 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.84 | **30.920** | 55.827 | 0.6121 | -21.502 | 31.45 / 30.38 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 34.24 | **22.709** | 41.738 | 0.4704 | -12.836 | 23.34 / 22.07 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 43.58 | **19.227** | 41.954 | 0.6505 | -7.915 | 18.69 / 19.77 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.20 | **17.343** | 30.798 | 0.6994 | -9.986 | 17.39 / 17.30 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.76 | **15.129** | 23.624 | 0.7249 | -5.822 | 14.13 / 16.17 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 25.23 | **13.131** | 23.274 | 0.4043 | -9.411 | 13.10 / 13.16 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 24.18 | **13.016** | 14.501 | -9.5674 | 12.837 | 13.07 / 12.96 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 41.35 | **12.506** | 15.362 | -1.7133 | 11.373 | 15.45 / 9.52 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 28.42 | **12.471** | 17.393 | 0.3807 | 5.762 | 13.13 / 11.80 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.00 | **12.248** | 21.277 | 0.6017 | 7.941 | 11.81 / 12.69 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.75 | **12.133** | 18.978 | 0.7639 | 1.147 | 11.46 / 12.81 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.14 | **11.461** | 23.596 | 0.6060 | -5.116 | 10.91 / 12.03 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.04 | **10.815** | 13.662 | -0.7166 | -10.245 | 11.36 / 10.27 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 23.00 | **10.694** | 14.996 | -9.2036 | 8.547 | 12.46 / 8.92 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 34.75 | **10.367** | 16.739 | 0.5338 | 5.175 | 9.19 / 11.61 |

## [v2] `vsn_tcn_patch` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.778** | Mean Station MAE: **6.680** | Median Station RMSE: **7.745**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 15.87 | **3.529** | 4.924 | 0.6950 | 0.446 | — / 3.53 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 18.10 | **3.578** | 4.796 | 0.6600 | 1.752 | — / 3.58 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.24 | **3.649** | 5.017 | 0.5012 | 0.881 | — / 3.65 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 16.52 | **3.798** | 5.272 | 0.6386 | -1.373 | — / 3.80 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.35 | **3.831** | 5.346 | 0.6185 | 1.861 | — / 3.83 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.65 | **3.858** | 5.253 | 0.6730 | 0.414 | — / 3.86 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 14.01 | **3.877** | 4.538 | 0.5953 | 3.493 | — / 3.88 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.56 | **3.889** | 5.163 | 0.6023 | 2.465 | — / 3.89 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.32 | **3.981** | 5.529 | 0.6683 | 1.144 | — / 3.98 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.42 | **3.991** | 5.749 | 0.5725 | 0.967 | — / 3.99 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.21 | **4.006** | 5.572 | 0.7134 | 0.999 | — / 4.01 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.45 | **4.023** | 5.551 | 0.6782 | 1.299 | — / 4.02 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.68 | **4.025** | 5.620 | 0.5964 | -0.593 | — / 4.03 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 382 | 14.96 | 17.31 | **4.065** | 5.145 | 0.5515 | 2.354 | — / 4.07 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.04 | **4.138** | 5.967 | 0.6704 | 1.563 | — / 4.14 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 57.98 | **30.384** | 54.012 | 0.6365 | -19.475 | — / 30.38 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 34.24 | **22.070** | 41.343 | 0.4875 | -13.644 | — / 22.07 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 45.26 | **19.773** | 41.185 | 0.6623 | -5.898 | — / 19.77 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 40.03 | **17.295** | 31.175 | 0.6920 | -11.105 | — / 17.30 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.22 | **16.169** | 25.114 | 0.6915 | -5.904 | — / 16.17 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 24.86 | **13.163** | 23.309 | 0.4012 | -9.668 | — / 13.16 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 24.29 | **12.962** | 14.515 | -9.5169 | 12.814 | — / 12.96 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 39.34 | **12.813** | 19.539 | 0.7488 | 1.878 | — / 12.81 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.60 | **12.694** | 22.537 | 0.5568 | 8.264 | — / 12.69 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.22 | **12.025** | 24.583 | 0.5888 | -5.592 | — / 12.03 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.55 | **11.797** | 16.664 | 0.4339 | 4.866 | — / 11.80 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 35.29 | **11.606** | 18.514 | 0.4382 | 5.426 | — / 11.61 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 41.73 | **10.549** | 14.529 | 0.7031 | 5.319 | — / 10.55 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 28.32 | **10.148** | 14.844 | 0.5110 | -0.989 | — / 10.15 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 462 | 10.86 | 20.52 | **9.968** | 11.648 | -6.4068 | 9.653 | — / 9.97 |

## [v2] `vsn_tcn_patch` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.833** | Mean Station MAE: **6.795** | Median Station RMSE: **7.897**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 11.20 | **2.900** | 3.424 | 0.7589 | 0.688 | 2.91 / 2.88 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 18.02 | **3.394** | 4.836 | 0.6517 | -0.115 | 3.45 / 3.33 |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 897 | 10.94 | 12.78 | **3.554** | 4.777 | -0.1070 | 1.845 | 3.47 / 3.65 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.96 | **3.575** | 5.015 | 0.5423 | 0.459 | 3.68 / 3.47 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.65 | **3.670** | 5.136 | 0.6472 | 1.029 | 3.67 / 3.67 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.52 | **3.740** | 5.172 | 0.6226 | 1.311 | 3.90 / 3.55 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.48 | **3.804** | 5.216 | 0.6481 | -0.466 | 3.77 / 3.84 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.12 | **4.105** | 5.844 | 0.5756 | 1.688 | 4.08 / 4.12 |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 763 | 14.97 | 17.33 | **4.111** | 5.119 | 0.5661 | 2.366 | 4.14 / 4.08 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.04 | **4.189** | 6.071 | 0.6639 | 0.381 | 4.15 / 4.23 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.10 | **4.270** | 6.072 | 0.5428 | 1.585 | 4.29 / 4.25 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.14 | **4.319** | 5.956 | 0.7098 | -1.222 | 4.32 / 4.32 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.53 | **4.326** | 5.882 | 0.6244 | 1.327 | 4.33 / 4.33 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.49 | **4.337** | 6.116 | 0.5315 | 0.127 | 4.44 / 4.23 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.16 | **4.349** | 6.090 | 0.6320 | 0.597 | 4.39 / 4.31 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 53.45 | **32.705** | 59.730 | 0.5560 | -23.895 | 31.98 / 33.43 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 32.41 | **22.480** | 42.046 | 0.4626 | -14.666 | 21.80 / 23.17 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.85 | **20.563** | 45.159 | 0.5951 | -9.645 | 20.25 / 20.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.99 | **17.693** | 29.825 | 0.7181 | -8.189 | 17.47 / 17.92 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.63 | **15.348** | 25.739 | 0.6735 | -8.951 | 14.84 / 15.87 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 24.98 | **13.946** | 24.500 | 0.3399 | -9.657 | 13.95 / 13.94 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 24.54 | **13.449** | 15.653 | -11.3134 | 13.191 | 13.52 / 13.38 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.00 | **12.779** | 21.659 | 0.6925 | 0.396 | 12.47 / 13.10 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 935 | 10.99 | 23.31 | **12.523** | 14.561 | -10.2739 | 12.317 | 12.26 / 12.79 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.01 | **12.164** | 21.044 | 0.6104 | 5.947 | 11.88 / 12.46 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.97 | **12.000** | 14.482 | -0.2974 | 10.701 | 11.81 / 12.19 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.71 | **11.711** | 16.789 | 0.4229 | 4.047 | 11.70 / 11.72 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 22.36 | **11.491** | 23.507 | 0.6090 | -5.902 | 11.10 / 11.89 |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 416 | 15.91 | 25.86 | **11.482** | 13.341 | -3.4889 | 9.954 | 11.32 / 11.64 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 37.90 | **11.347** | 13.272 | -1.3854 | 8.274 | 10.91 / 11.83 |
