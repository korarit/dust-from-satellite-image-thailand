# รายงานผลการประเมินรายสถานี (PM25) — Per-Station Breakdown

> Generated: `2026-12-06T08:02:23.439382+00:00`
> Full Per-Station CSV (ทุกสถานี): [`station_metrics_pm25.csv`](station_metrics_pm25.csv)
> Top-15 Ranking Filter: stations with `N >= 30` samples (all stations remain in CSV).

## `itransformer` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `itransformer` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `itransformer` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `itransformer` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `itransformer` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `itransformer` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `itransformer` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `itransformer` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tabm` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `tabm` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tabm` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `tabm` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tabm` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `tabm` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tabm` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `tabm` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `temporal_ir_net` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tft_lite` | `day` | `full` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `tft_lite` | `day_night_stitched` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tft_lite` | `night` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `tft_lite` | `single24h` | `full` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tft_lite` | `day` | `pure_satellite` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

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

## `tft_lite` | `day_night_stitched` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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

## `tft_lite` | `night` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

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

## `tft_lite` | `single24h` | `pure_satellite` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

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
