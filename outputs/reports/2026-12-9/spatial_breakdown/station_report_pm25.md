# รายงานผลการประเมินรายสถานี (PM25) — Per-Station Breakdown

> Generated: `2026-12-09T15:59:45.138931+00:00`
> Full Per-Station CSV (ทุกสถานี): [`station_metrics_pm25.csv`](station_metrics_pm25.csv)
> Top-15 Ranking Filter: stations with `N >= 30` samples (all stations remain in CSV).

## [v1] `itransformer` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.434** | Mean Station MAE: **6.427** | Median Station RMSE: **7.164**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.99 | **3.414** | 4.446 | 0.7572 | 0.552 | 3.41 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.25 | **3.556** | 4.675 | 0.7031 | 1.155 | 3.56 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 16.31 | **3.727** | 5.009 | 0.5220 | 1.499 | 3.73 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 18.68 | **3.743** | 4.861 | 0.6832 | 0.934 | 3.74 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 17.66 | **3.791** | 5.361 | 0.5726 | -0.521 | 3.79 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.20 | **3.951** | 5.070 | 0.5660 | 1.561 | 3.95 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.23 | **3.982** | 5.354 | 0.7437 | 1.379 | 3.98 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 18.80 | **4.000** | 5.142 | 0.7192 | 0.587 | 4.00 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.63 | **4.018** | 5.188 | 0.6789 | 1.054 | 4.02 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.05 | **4.104** | 5.462 | 0.6161 | -0.958 | 4.10 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 16.09 | **4.163** | 5.924 | 0.5031 | -1.484 | 4.16 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.33 | **4.198** | 5.433 | 0.6775 | 0.927 | 4.20 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.30 | **4.257** | 5.732 | 0.5962 | 0.838 | 4.26 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.37 | **4.276** | 5.863 | 0.6382 | 0.868 | 4.28 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 18.93 | **4.335** | 6.007 | 0.6714 | -0.696 | 4.33 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 59.62 | **31.706** | 54.508 | 0.6307 | -17.621 | 31.71 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 32.16 | **21.159** | 41.884 | 0.4592 | -14.114 | 21.16 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 39.47 | **20.483** | 46.929 | 0.5639 | -12.350 | 20.48 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 40.57 | **18.642** | 31.379 | 0.5109 | -10.491 | 18.64 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 39.12 | **16.252** | 31.046 | 0.6946 | -12.112 | 16.25 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.19 | **13.496** | 21.519 | 0.6976 | 3.442 | 13.50 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.34 | **12.705** | 21.998 | 0.4690 | -7.402 | 12.71 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 29.29 | **12.445** | 22.414 | 0.5545 | 7.502 | 12.45 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.38 | **12.160** | 17.347 | 0.3814 | 4.744 | 12.16 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 22.89 | **11.312** | 23.469 | 0.5942 | -4.823 | 11.31 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 21.02 | **10.508** | 11.093 | -1.6414 | 10.508 | 10.51 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 33.88 | **10.154** | 14.317 | 0.6539 | 4.574 | 10.15 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 20.89 | **9.925** | 10.693 | -4.7965 | 9.675 | 9.93 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 38.89 | **9.892** | 13.662 | 0.7417 | 2.432 | 9.89 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 38.91 | **9.771** | 11.324 | -0.4869 | 8.752 | 9.77 / — |

## [v1] `itransformer` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.576** | Mean Station MAE: **6.577** | Median Station RMSE: **7.293**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.64 | **3.520** | 4.581 | 0.7392 | 1.203 | 3.41 / 3.63 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.52 | **3.660** | 4.762 | 0.6800 | 1.305 | 3.56 / 3.78 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 18.12 | **3.823** | 5.307 | 0.5805 | -0.014 | 3.79 / 3.86 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.80 | **3.879** | 5.024 | 0.6624 | 1.184 | 3.74 / 4.02 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.19 | **3.958** | 5.202 | 0.5075 | 1.688 | 3.95 / 3.97 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.14 | **3.983** | 5.206 | 0.7146 | 0.955 | 4.00 / 3.97 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.36 | **4.035** | 5.757 | 0.5266 | -1.281 | 4.16 / 3.90 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.70 | **4.061** | 5.450 | 0.7276 | 1.962 | 3.98 / 4.14 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.06 | **4.083** | 5.225 | 0.6615 | 1.545 | 4.02 / 4.15 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.99 | **4.088** | 5.279 | 0.6832 | 0.667 | 4.20 / 3.98 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.86 | **4.253** | 5.537 | 0.6035 | -0.086 | 4.10 / 4.40 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.41 | **4.312** | 5.772 | 0.5828 | 1.043 | 4.26 / 4.37 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.43 | **4.326** | 5.955 | 0.6766 | -0.223 | 4.33 / 4.32 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.41 | **4.368** | 5.822 | 0.6977 | -0.281 | 4.49 / 4.25 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.75 | **4.378** | 5.879 | 0.6840 | 1.219 | 4.59 / 4.16 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 58.59 | **33.336** | 58.472 | 0.5745 | -18.761 | 31.71 / 34.97 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 38.92 | **22.378** | 50.204 | 0.4996 | -12.568 | 20.48 / 24.31 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 34.34 | **22.084** | 42.386 | 0.4539 | -12.736 | 21.16 / 23.03 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 41.97 | **19.074** | 31.699 | 0.5048 | -9.612 | 18.64 / 19.52 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.90 | **16.562** | 31.663 | 0.6823 | -11.283 | 16.25 / 16.87 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 40.83 | **15.246** | 16.366 | -4.0746 | 15.092 | 14.56 / 15.96 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.79 | **13.483** | 21.519 | 0.6965 | 3.184 | 13.50 / 13.47 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.80 | **12.546** | 21.115 | 0.5097 | -6.836 | 12.71 / 12.39 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 29.67 | **12.478** | 22.212 | 0.5660 | 7.613 | 12.45 / 12.51 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.95 | **11.980** | 16.800 | 0.4222 | 5.290 | 12.16 / 11.79 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.06 | **11.962** | 24.444 | 0.5772 | -5.197 | 11.31 / 12.63 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.65 | **10.430** | 12.552 | 0.0255 | 9.384 | 9.34 / 11.54 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 33.21 | **10.342** | 15.074 | 0.6219 | 3.632 | 10.15 / 10.54 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.63 | **10.297** | 11.476 | -0.7833 | 10.000 | 9.65 / 11.00 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.35 | **10.168** | 11.640 | -0.5579 | 9.367 | 9.77 / 10.57 |

## [v1] `itransformer` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.639** | Mean Station MAE: **6.678** | Median Station RMSE: **7.291**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.30 | **3.629** | 4.715 | 0.7204 | 1.868 | — / 3.63 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.83 | **3.781** | 4.861 | 0.6507 | 1.478 | — / 3.78 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 18.62 | **3.856** | 5.249 | 0.5889 | 0.522 | — / 3.86 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.63 | **3.901** | 5.579 | 0.5515 | -1.069 | — / 3.90 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.18 | **3.966** | 5.334 | 0.4363 | 1.819 | — / 3.97 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.48 | **3.967** | 5.271 | 0.7099 | 1.332 | — / 3.97 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.64 | **3.976** | 5.119 | 0.6894 | 0.403 | — / 3.98 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 18.92 | **4.017** | 5.184 | 0.6413 | 1.437 | — / 4.02 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 23.19 | **4.144** | 5.549 | 0.7096 | 2.576 | — / 4.14 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.52 | **4.152** | 5.264 | 0.6416 | 2.062 | — / 4.15 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.41 | **4.158** | 5.623 | 0.7073 | 0.936 | — / 4.16 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.71 | **4.245** | 5.659 | 0.7193 | -0.106 | — / 4.25 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 23.75 | **4.276** | 5.905 | 0.7181 | -0.352 | — / 4.28 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.95 | **4.316** | 5.902 | 0.6818 | 0.254 | — / 4.32 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 25.52 | **4.368** | 5.812 | 0.5684 | 1.252 | — / 4.37 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 57.56 | **34.965** | 62.184 | 0.5182 | -19.901 | — / 34.97 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.37 | **24.313** | 53.341 | 0.4335 | -12.790 | — / 24.31 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 36.55 | **23.027** | 42.890 | 0.4484 | -11.333 | — / 23.03 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 43.43 | **19.523** | 32.028 | 0.4983 | -8.695 | — / 19.52 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 40.68 | **16.874** | 32.272 | 0.6700 | -10.448 | — / 16.87 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.39 | **13.470** | 21.520 | 0.6953 | 2.924 | — / 13.47 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.23 | **12.627** | 25.401 | 0.5609 | -5.579 | — / 12.63 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.07 | **12.513** | 22.004 | 0.5775 | 7.727 | — / 12.51 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 28.26 | **12.389** | 20.201 | 0.5503 | -6.274 | — / 12.39 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 28.54 | **11.795** | 16.219 | 0.4638 | 5.852 | — / 11.79 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 29.92 | **11.536** | 13.889 | -0.1928 | 10.694 | — / 11.54 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 40.18 | **10.998** | 11.958 | -0.8837 | 10.757 | — / 11.00 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.31 | **10.738** | 15.450 | 0.7463 | 6.761 | — / 10.74 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 39.78 | **10.569** | 11.952 | -0.6300 | 9.990 | — / 10.57 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 32.50 | **10.539** | 15.834 | 0.5891 | 2.639 | — / 10.54 |

## [v1] `itransformer` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.808** | Mean Station MAE: **7.028** | Median Station RMSE: **7.688**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.25 | **3.729** | 4.960 | -0.1165 | 2.797 | 3.77 / 3.68 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.55 | **4.069** | 5.267 | 0.6847 | 0.224 | 4.11 / 4.02 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.89 | **4.090** | 5.380 | 0.5916 | 1.676 | 4.04 / 4.15 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.79 | **4.236** | 5.481 | 0.6267 | 2.358 | 4.30 / 4.17 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.63 | **4.288** | 5.990 | 0.3469 | 1.130 | 4.28 / 4.30 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.74 | **4.299** | 6.103 | 0.4681 | -0.900 | 4.28 / 4.33 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.01 | **4.316** | 5.593 | 0.6122 | 1.496 | 4.29 / 4.35 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.98 | **4.348** | 5.725 | 0.5760 | -0.974 | 4.27 / 4.43 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.12 | **4.384** | 5.964 | 0.4702 | 0.987 | 4.41 / 4.36 |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 342 | 22.02 | 23.17 | **4.442** | 6.052 | 0.6383 | 1.151 | 4.28 / 5.88 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 17.77 | **4.467** | 6.133 | 0.7918 | -1.337 | 4.47 / 4.46 |
| `OPENAQ_368405` | Bang Khae Phirom Park | ภาคกลางและตะวันตก | 936 | 16.45 | 18.91 | **4.470** | 6.338 | 0.4660 | 2.457 | 4.38 / 4.56 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.95 | **4.516** | 6.021 | 0.5151 | 1.336 | 4.42 / 4.61 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.27 | **4.660** | 5.974 | 0.7081 | -2.090 | 4.65 / 4.67 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.28 | **4.700** | 6.174 | 0.5225 | -0.087 | 4.57 / 4.83 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 53.03 | **37.846** | 66.965 | 0.4419 | -24.319 | 37.59 / 38.10 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.38 | **24.877** | 54.041 | 0.4202 | -12.107 | 25.11 / 24.64 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.26 | **22.038** | 41.382 | 0.4794 | -9.810 | 21.75 / 22.33 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 34.27 | **21.462** | 43.034 | 0.4131 | -16.910 | 21.61 / 21.31 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.02 | **18.282** | 31.812 | 0.5012 | -8.563 | 17.89 / 18.69 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 39.41 | **14.447** | 16.762 | -4.3236 | 13.667 | 14.38 / 14.51 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.81 | **13.623** | 23.365 | 0.6422 | 1.203 | 13.32 / 13.93 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.09 | **13.088** | 18.508 | 0.2987 | 6.432 | 13.11 / 13.07 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 42.19 | **13.012** | 15.042 | -2.0640 | 12.563 | 12.27 / 13.82 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.12 | **12.799** | 21.461 | 0.4935 | -5.522 | 12.95 / 12.64 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.25 | **11.937** | 23.511 | 0.6088 | -4.010 | 11.51 / 12.37 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.34 | **10.852** | 19.968 | 0.6493 | 6.276 | 10.61 / 11.10 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 39.97 | **10.774** | 15.288 | 0.6740 | 3.531 | 10.62 / 10.93 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 31.94 | **10.663** | 15.337 | 0.6086 | 2.358 | 10.78 / 10.54 |
| `OPENAQ_225666` | Phayao Provincial, Phayao | ภาคเหนือ | 947 | 33.44 | 29.86 | **10.505** | 19.762 | 0.7031 | -3.584 | 10.18 / 10.84 |

## [v1] `tabm` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.533** | Mean Station MAE: **7.595** | Median Station RMSE: **8.830**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.51 | **4.223** | 5.860 | 0.5781 | 1.069 | 4.22 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 21.30 | **4.559** | 6.617 | 0.6085 | 0.451 | 4.56 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 18.93 | **4.766** | 6.523 | 0.4295 | 1.184 | 4.77 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.43 | **4.905** | 6.790 | 0.4962 | 1.022 | 4.91 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 22.63 | **4.923** | 7.228 | 0.5282 | 0.039 | 4.92 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 15.20 | **4.954** | 6.212 | -0.5822 | 3.168 | 4.95 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.18 | **4.959** | 6.835 | 0.3986 | 0.171 | 4.96 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.92 | **4.971** | 7.464 | 0.1716 | 1.737 | 4.97 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.62 | **5.028** | 7.129 | 0.4851 | 0.941 | 5.03 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.64 | **5.037** | 6.834 | 0.4926 | 1.398 | 5.04 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 18.69 | **5.065** | 7.343 | 0.5090 | -0.933 | 5.07 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 15.76 | **5.072** | 7.219 | 0.2621 | -1.815 | 5.07 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 22.58 | **5.081** | 7.269 | 0.5206 | -0.985 | 5.08 / — |
| `OPENAQ_368408` | Phra Nakhon Park | ภาคกลางและตะวันตก | 473 | 17.51 | 18.71 | **5.085** | 7.204 | 0.5130 | 1.196 | 5.08 / — |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 478 | 17.08 | 18.29 | **5.117** | 6.784 | 0.4976 | 1.202 | 5.12 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 55.47 | **38.404** | 64.168 | 0.4882 | -21.766 | 38.40 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 36.39 | **24.913** | 56.355 | 0.3711 | -15.427 | 24.91 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 33.26 | **22.526** | 41.930 | 0.4580 | -13.015 | 22.53 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 39.20 | **20.915** | 35.611 | 0.3701 | -11.864 | 20.91 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 36.10 | **20.383** | 38.724 | 0.5248 | -15.132 | 20.38 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.26 | **14.948** | 23.608 | 0.6361 | 3.511 | 14.95 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.44 | **14.104** | 23.660 | 0.3857 | -7.308 | 14.10 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 26.18 | **12.822** | 16.482 | -0.5804 | -10.554 | 12.82 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 39.83 | **12.809** | 17.097 | 0.5956 | 3.366 | 12.81 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 24.30 | **12.567** | 24.395 | 0.5616 | -3.417 | 12.57 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.75 | **12.558** | 15.351 | -0.4583 | 11.437 | 12.56 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 31.62 | **12.481** | 17.283 | 0.4957 | 2.311 | 12.48 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 26.30 | **12.022** | 17.954 | 0.3373 | 3.669 | 12.02 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 28.93 | **11.866** | 18.043 | 0.6087 | -0.924 | 11.87 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 31.20 | **11.729** | 25.138 | 0.6542 | -6.371 | 11.73 / — |

## [v1] `tabm` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.707** | Mean Station MAE: **7.911** | Median Station RMSE: **9.000**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.60 | **4.674** | 6.339 | 0.5006 | 2.164 | 4.22 / 5.13 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.40 | **4.812** | 6.716 | 0.5863 | 1.665 | 4.56 / 5.08 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 15.38 | **4.945** | 6.205 | -0.4698 | 3.155 | 4.95 / 4.76 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.78 | **4.961** | 7.078 | 0.2845 | -0.853 | 5.07 / 4.84 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.15 | **5.150** | 7.164 | 0.5319 | -0.504 | 5.07 / 5.24 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.52 | **5.168** | 6.916 | 0.3603 | 1.907 | 4.77 / 5.58 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.28 | **5.175** | 7.310 | 0.2041 | 2.139 | 4.97 / 5.39 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.63 | **5.240** | 6.956 | 0.3741 | 0.685 | 4.96 / 5.52 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.87 | **5.282** | 6.923 | 0.4952 | 1.690 | 5.12 / 5.45 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.94 | **5.301** | 7.258 | 0.5690 | -0.415 | 5.35 / 5.25 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 20.13 | **5.313** | 7.036 | 0.4625 | 1.928 | 5.04 / 5.59 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 18.95 | **5.314** | 7.228 | 0.0489 | 3.444 | 5.40 / 5.23 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.58 | **5.322** | 6.912 | 0.4797 | 1.577 | 5.12 / 5.53 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.28 | **5.331** | 7.047 | 0.2993 | 3.067 | 5.28 / 5.38 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.97 | **5.343** | 7.198 | 0.4111 | 1.651 | 4.91 / 5.79 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 52.03 | **43.122** | 72.067 | 0.3536 | -25.314 | 38.40 / 47.84 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 36.08 | **26.957** | 57.904 | 0.3343 | -15.415 | 24.91 / 29.04 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 31.43 | **25.183** | 46.210 | 0.3509 | -15.641 | 22.53 / 27.89 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 34.39 | **22.533** | 42.897 | 0.4169 | -16.788 | 20.38 / 24.70 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 38.49 | **21.926** | 36.905 | 0.3287 | -13.097 | 20.91 / 22.98 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.15 | **16.072** | 24.911 | 0.5932 | 2.541 | 14.95 / 17.21 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.84 | **13.717** | 23.177 | 0.4093 | -7.796 | 14.10 / 13.33 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.95 | **13.484** | 26.295 | 0.5107 | -3.309 | 12.57 / 14.42 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 30.50 | **12.915** | 28.037 | 0.5742 | -7.129 | 11.73 / 14.11 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 38.98 | **12.810** | 17.646 | 0.5657 | 2.548 | 12.81 / 12.81 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.64 | **12.653** | 14.317 | -2.8839 | 9.897 | 13.71 / 11.54 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 33.22 | **12.585** | 17.078 | 0.5147 | 3.640 | 12.48 / 12.70 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.05 | **12.193** | 14.889 | -0.3714 | 10.779 | 12.56 / 11.82 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.70 | **12.180** | 18.528 | 0.5897 | -2.334 | 11.87 / 12.50 |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 502 | 36.54 | 27.27 | **11.970** | 15.360 | -0.4010 | -9.266 | 12.82 / 11.11 |

## [v1] `tabm` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.906** | Mean Station MAE: **8.260** | Median Station RMSE: **9.033**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 54 | 19.07 | 18.62 | **4.527** | 8.035 | 0.0255 | -0.454 | — / 4.53 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.85 | **4.844** | 6.929 | 0.3081 | 0.150 | — / 4.84 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 23.56 | **5.078** | 6.819 | 0.5615 | 2.944 | — / 5.08 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 18.33 | **5.094** | 6.607 | 0.1278 | 3.211 | — / 5.09 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 18.71 | **5.135** | 6.795 | 0.4193 | 3.285 | — / 5.13 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 18.72 | **5.226** | 6.992 | 0.0313 | 3.364 | — / 5.23 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.62 | **5.235** | 6.979 | 0.5550 | -0.072 | — / 5.24 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.42 | **5.251** | 7.074 | 0.5921 | 0.041 | — / 5.25 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 21.11 | **5.265** | 7.165 | 0.5692 | 0.508 | — / 5.26 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 19.58 | **5.385** | 7.092 | 0.2565 | 3.236 | — / 5.38 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.66 | **5.391** | 7.144 | 0.2384 | 2.564 | — / 5.39 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.23 | **5.447** | 7.064 | 0.4789 | 2.076 | — / 5.45 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 19.10 | **5.524** | 7.077 | 0.3489 | 1.206 | — / 5.52 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 466 | 16.92 | 18.88 | **5.532** | 7.040 | 0.4612 | 1.962 | — / 5.53 |
| `OPENAQ_225590` | Sai Mai District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 24.16 | 25.05 | **5.535** | 7.408 | 0.5586 | 0.893 | — / 5.54 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 48.59 | **47.839** | 79.183 | 0.2188 | -28.863 | — / 47.84 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 35.76 | **29.044** | 59.445 | 0.2965 | -15.404 | — / 29.04 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 29.57 | **27.890** | 50.195 | 0.2445 | -18.315 | — / 27.89 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 32.68 | **24.698** | 46.724 | 0.3082 | -18.455 | — / 24.70 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 37.74 | **22.979** | 38.207 | 0.2860 | -14.381 | — / 22.98 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 39.02 | **17.212** | 26.166 | 0.5495 | 1.557 | — / 17.21 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.61 | **14.421** | 28.106 | 0.4624 | -3.199 | — / 14.42 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 42.84 | **14.169** | 16.406 | -2.5458 | 13.413 | — / 14.17 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 29.78 | **14.110** | 30.679 | 0.4954 | -7.891 | — / 14.11 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 46.03 | **13.646** | 18.175 | 0.6489 | 3.485 | — / 13.65 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 26.25 | **13.333** | 22.687 | 0.4328 | -8.280 | — / 13.33 |
| `OPENAQ_225692` | Health Promotion Hospital Sob Pad, Lampang | ภาคเหนือ | 136 | 39.95 | 36.04 | **12.935** | 18.657 | 0.5841 | -3.909 | — / 12.94 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 38.12 | **12.812** | 18.190 | 0.5347 | 1.712 | — / 12.81 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 34.91 | **12.695** | 16.859 | 0.5341 | 5.043 | — / 12.70 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 26.46 | **12.496** | 19.004 | 0.5708 | -3.753 | — / 12.50 |

## [v1] `tabm` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.542** | Mean Station MAE: **7.879** | Median Station RMSE: **8.700**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.96 | **4.392** | 6.244 | 0.2903 | 1.459 | 4.37 / 4.42 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.46 | **4.434** | 6.281 | 0.6382 | 0.729 | 4.43 / 4.44 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.58 | **4.516** | 5.994 | 0.5535 | 2.143 | 4.22 / 4.82 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.31 | **4.694** | 6.715 | 0.3560 | -1.324 | 4.65 / 4.74 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.89 | **4.857** | 6.562 | 0.4430 | -0.062 | 4.86 / 4.86 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.30 | **4.985** | 6.820 | 0.3073 | 2.160 | 5.00 / 4.97 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.38 | **5.022** | 6.966 | 0.5574 | -0.279 | 4.92 / 5.12 |
| `OPENAQ_368405` | Bang Khae Phirom Park | ภาคกลางและตะวันตก | 936 | 16.45 | 18.69 | **5.024** | 7.028 | 0.3434 | 2.243 | 4.93 / 5.12 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.30 | **5.087** | 6.853 | 0.3718 | 1.683 | 4.97 / 5.20 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.05 | **5.110** | 6.684 | 0.3697 | 2.838 | 5.02 / 5.21 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.73 | **5.126** | 7.142 | 0.3611 | -0.637 | 5.20 / 5.05 |
| `OPENAQ_368399` | Benjakitti Park | ภาคกลางและตะวันตก | 944 | 17.00 | 18.17 | **5.142** | 6.687 | 0.5129 | 1.169 | 5.11 / 5.17 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.59 | **5.152** | 6.929 | 0.4543 | 1.272 | 5.11 / 5.20 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.81 | **5.168** | 7.024 | 0.5964 | 0.454 | 5.32 / 5.01 |
| `OPENAQ_368395` | Thonburirom Park | ภาคกลางและตะวันตก | 940 | 17.78 | 19.11 | **5.267** | 7.081 | 0.5413 | 1.324 | 5.23 / 5.30 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 49.57 | **44.464** | 74.835 | 0.3030 | -27.779 | 41.80 / 47.12 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 34.76 | **28.851** | 61.356 | 0.2526 | -16.736 | 27.43 / 30.30 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.16 | **25.140** | 45.441 | 0.3723 | -13.907 | 23.52 / 26.79 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 32.77 | **24.220** | 45.710 | 0.3379 | -18.409 | 23.87 / 24.58 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 37.45 | **21.920** | 37.434 | 0.3093 | -14.136 | 21.12 / 22.75 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 39.54 | **16.885** | 25.820 | 0.5630 | 1.932 | 15.57 / 18.21 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 40.32 | **16.298** | 18.430 | -5.4357 | 14.583 | 15.34 / 17.31 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.17 | **13.890** | 23.616 | 0.3867 | -7.466 | 14.32 / 13.46 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 28.60 | **13.858** | 30.489 | 0.4965 | -9.023 | 12.62 / 15.10 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 33.12 | **13.723** | 18.521 | 0.4293 | 3.540 | 13.27 / 14.21 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.91 | **13.396** | 26.494 | 0.5033 | -4.345 | 12.90 / 13.90 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.15 | **12.672** | 19.100 | 0.5640 | -2.880 | 12.76 / 12.58 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 38.28 | **12.647** | 17.300 | 0.5826 | 1.845 | 12.43 / 12.87 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.71 | **12.059** | 18.166 | 0.3244 | 3.053 | 12.16 / 11.96 |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 502 | 36.54 | 27.13 | **12.017** | 15.478 | -0.4227 | -9.412 | 12.23 / 11.80 |

## [v1] `temporal_ir_net` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.304** | Mean Station MAE: **6.232** | Median Station RMSE: **7.064**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.54 | **2.855** | 3.624 | 0.4159 | 1.089 | 2.85 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.66 | **3.453** | 4.505 | 0.7507 | 0.223 | 3.45 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.21 | **3.728** | 4.691 | 0.7049 | 1.465 | 3.73 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.03 | **3.758** | 5.090 | 0.7454 | 0.346 | 3.76 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.82 | **3.830** | 5.389 | 0.7403 | 1.962 | 3.83 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.62 | **3.906** | 5.149 | 0.5523 | 1.975 | 3.91 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.84 | **3.917** | 4.949 | 0.6673 | 1.745 | 3.92 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.18 | **3.957** | 5.265 | 0.6693 | 1.613 | 3.96 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.27 | **3.964** | 5.045 | 0.7297 | 1.052 | 3.96 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.06 | **4.017** | 5.261 | 0.7392 | 0.349 | 4.02 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.33 | **4.053** | 5.290 | 0.7165 | 0.649 | 4.05 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.47 | **4.072** | 5.624 | 0.7144 | 0.874 | 4.07 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.38 | **4.079** | 5.287 | 0.6947 | -0.023 | 4.08 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.79 | **4.089** | 5.529 | 0.6783 | 1.284 | 4.09 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.57 | **4.112** | 5.700 | 0.7041 | -0.055 | 4.11 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 59.21 | **30.860** | 56.287 | 0.6062 | -18.026 | 30.86 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 43.26 | **18.802** | 43.522 | 0.6249 | -8.554 | 18.80 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 41.13 | **16.391** | 31.288 | 0.6982 | -5.141 | 16.39 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 44.00 | **15.128** | 25.219 | 0.6841 | -7.067 | 15.13 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 41.71 | **15.080** | 28.007 | 0.7514 | -9.523 | 15.08 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 48.64 | **14.644** | 23.539 | 0.6382 | 10.900 | 14.64 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.55 | **13.109** | 24.038 | 0.4876 | 10.758 | 13.11 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 31.43 | **12.633** | 14.788 | -0.3533 | 12.113 | 12.63 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.02 | **11.910** | 19.870 | 0.5668 | -6.722 | 11.91 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 26.89 | **11.893** | 14.130 | -4.6201 | 11.664 | 11.89 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.22 | **10.808** | 15.260 | 0.5212 | 4.589 | 10.81 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 20.70 | **9.854** | 10.823 | -4.9374 | 9.492 | 9.85 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 41.67 | **9.478** | 13.269 | 0.7564 | 5.212 | 9.48 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 29.41 | **9.475** | 12.195 | 0.1347 | -7.320 | 9.47 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.06 | **9.460** | 13.830 | 0.6771 | 5.754 | 9.46 / — |

## [v1] `temporal_ir_net` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.451** | Mean Station MAE: **6.350** | Median Station RMSE: **7.168**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.12 | **3.491** | 4.573 | 0.7401 | 0.682 | 3.45 / 3.53 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.98 | **3.867** | 5.116 | 0.6754 | 1.463 | 3.96 / 3.77 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.31 | **3.892** | 4.872 | 0.6825 | 1.694 | 3.73 / 4.06 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.78 | **3.956** | 5.192 | 0.5094 | 2.282 | 3.91 / 4.01 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.85 | **3.978** | 5.397 | 0.7328 | 2.112 | 3.83 / 4.13 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.34 | **4.003** | 5.052 | 0.7313 | 1.162 | 3.96 / 4.04 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.42 | **4.028** | 5.061 | -0.1621 | 2.964 | 2.85 / 5.20 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.27 | **4.067** | 5.097 | 0.6334 | 2.054 | 3.92 / 4.24 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.91 | **4.073** | 5.280 | 0.7401 | 0.446 | 4.02 / 4.13 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.68 | **4.094** | 5.622 | 0.7117 | 0.022 | 4.11 / 4.08 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.49 | **4.117** | 5.353 | 0.7157 | 0.929 | 3.76 / 4.48 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.70 | **4.170** | 5.576 | 0.7157 | 1.169 | 4.07 / 4.27 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.97 | **4.176** | 5.373 | 0.6719 | 0.644 | 4.08 / 4.28 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 18.73 | **4.223** | 5.631 | 0.8245 | -0.375 | 4.42 / 4.03 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 20.98 | **4.250** | 5.571 | 0.6835 | 1.367 | 4.05 / 4.45 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.95 | **32.503** | 59.155 | 0.5645 | -19.402 | 30.86 / 34.15 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 42.07 | **19.214** | 44.531 | 0.6063 | -9.420 | 18.80 / 19.64 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 39.52 | **17.749** | 34.022 | 0.6482 | -7.555 | 16.39 / 19.13 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.43 | **15.854** | 26.459 | 0.6549 | -8.149 | 15.13 / 16.61 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.93 | **15.562** | 29.447 | 0.7252 | -10.248 | 15.08 / 16.05 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 48.66 | **15.209** | 23.246 | 0.6458 | 11.055 | 14.64 / 15.78 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.72 | **12.325** | 22.696 | 0.5469 | 9.656 | 13.11 / 11.52 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.20 | **11.629** | 19.394 | 0.5864 | -6.437 | 11.91 / 11.35 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.89 | **11.402** | 13.696 | -0.1603 | 10.621 | 12.63 / 10.15 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.37 | **10.978** | 15.289 | 0.5214 | 4.713 | 10.81 / 11.15 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.47 | **10.738** | 11.963 | -1.7116 | 9.726 | 11.46 / 9.98 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.24 | **10.549** | 12.206 | -0.7129 | 10.261 | 9.02 / 12.10 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.76 | **10.080** | 12.977 | -0.5487 | -9.528 | 11.44 / 8.72 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 24.44 | **9.731** | 12.191 | -3.1724 | 9.182 | 11.89 / 7.47 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.66 | **9.645** | 13.475 | 0.7468 | 5.222 | 9.48 / 9.82 |

## [v1] `temporal_ir_net` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.579** | Mean Station MAE: **6.443** | Median Station RMSE: **7.288**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.58 | **3.530** | 4.642 | 0.7290 | 1.151 | — / 3.53 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.76 | **3.773** | 4.956 | 0.6824 | 1.305 | — / 3.77 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.96 | **4.009** | 5.235 | 0.4570 | 2.599 | — / 4.01 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 18.42 | **4.028** | 5.543 | 0.8288 | -0.693 | — / 4.03 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.42 | **4.042** | 5.059 | 0.7328 | 1.275 | — / 4.04 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.41 | **4.059** | 5.050 | 0.6597 | 1.927 | — / 4.06 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.79 | **4.076** | 5.542 | 0.7194 | 0.099 | — / 4.08 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.76 | **4.130** | 5.300 | 0.7407 | 0.545 | — / 4.13 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.88 | **4.133** | 5.405 | 0.7244 | 2.271 | — / 4.13 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.31 | **4.154** | 5.479 | 0.7384 | -0.893 | — / 4.15 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 18.76 | **4.241** | 5.264 | 0.5904 | 2.413 | — / 4.24 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.05 | **4.259** | 5.665 | 0.7384 | -2.334 | — / 4.26 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.95 | **4.269** | 5.528 | 0.7172 | 1.470 | — / 4.27 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.56 | **4.275** | 5.459 | 0.6469 | 1.319 | — / 4.28 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 15.78 | **4.282** | 5.964 | 0.4873 | -1.918 | — / 4.28 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.68 | **34.146** | 61.891 | 0.5227 | -20.778 | — / 34.15 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 40.86 | **19.636** | 45.539 | 0.5871 | -10.304 | — / 19.64 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.87 | **19.132** | 36.597 | 0.5984 | -10.014 | — / 19.13 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.84 | **16.610** | 27.692 | 0.6249 | -9.277 | — / 16.61 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 40.15 | **16.047** | 30.830 | 0.6988 | -10.978 | — / 16.05 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 48.68 | **15.781** | 22.945 | 0.6535 | 11.213 | — / 15.78 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 41.88 | **12.097** | 13.650 | -1.1259 | 12.089 | — / 12.10 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.87 | **11.523** | 21.238 | 0.6064 | 8.530 | — / 11.52 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 28.38 | **11.351** | 18.910 | 0.6059 | -6.155 | — / 11.35 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.52 | **11.153** | 15.319 | 0.5216 | 4.839 | — / 11.15 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 24.32 | **10.308** | 20.454 | 0.7153 | -4.493 | — / 10.31 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.33 | **10.152** | 12.491 | 0.0353 | 9.106 | — / 10.15 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 41.64 | **9.816** | 13.682 | 0.7367 | 5.233 | — / 9.82 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 22.94 | **9.617** | 40.760 | 0.0239 | -1.607 | — / 9.62 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 28.91 | **9.333** | 13.834 | 0.7725 | -1.301 | — / 9.33 |

## [v1] `temporal_ir_net` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.456** | Mean Station MAE: **6.391** | Median Station RMSE: **7.211**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 13.79 | **2.495** | 3.301 | 0.5055 | -0.663 | 2.53 / 2.46 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.34 | **3.827** | 4.831 | 0.7099 | 1.905 | 3.85 / 3.81 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.18 | **3.924** | 5.178 | 0.5120 | 1.678 | 3.88 / 3.97 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.17 | **3.932** | 4.954 | 0.6717 | 1.553 | 3.87 / 4.00 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.36 | **4.117** | 5.691 | 0.7046 | -0.297 | 4.14 / 4.10 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.44 | **4.140** | 5.172 | 0.7184 | 1.254 | 4.16 / 4.12 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.12 | **4.154** | 5.199 | 0.6187 | 1.906 | 4.09 / 4.22 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.75 | **4.160** | 5.391 | 0.6696 | 0.426 | 4.17 / 4.15 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.30 | **4.167** | 5.382 | 0.4360 | 2.339 | 4.12 / 4.22 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.19 | **4.216** | 5.482 | 0.7018 | 0.623 | 4.16 / 4.28 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 22.93 | **4.222** | 5.802 | 0.6998 | -0.754 | 4.25 / 4.19 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.41 | **4.237** | 5.424 | 0.7257 | 0.950 | 4.21 / 4.26 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.78 | **4.336** | 5.660 | 0.5856 | -0.168 | 4.29 / 4.39 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.58 | **4.363** | 5.850 | 0.5714 | 0.212 | 4.37 / 4.36 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 21.34 | **4.365** | 5.724 | 0.6658 | 1.735 | 4.37 / 4.36 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 58.46 | **32.850** | 58.481 | 0.5744 | -18.890 | 32.27 / 33.43 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.26 | **20.601** | 47.709 | 0.5481 | -10.229 | 20.52 / 20.68 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.10 | **18.521** | 36.345 | 0.5985 | -9.973 | 18.16 / 18.89 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 38.67 | **16.432** | 30.484 | 0.7055 | -12.513 | 16.17 / 16.69 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.60 | **16.141** | 27.016 | 0.6403 | -8.981 | 15.85 / 16.45 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.87 | **12.866** | 19.619 | 0.7477 | 8.265 | 12.80 / 12.93 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.48 | **11.794** | 19.580 | 0.5784 | -6.153 | 11.93 / 11.66 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.79 | **11.549** | 13.770 | -0.1729 | 10.521 | 11.57 / 11.53 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.81 | **11.495** | 20.821 | 0.6186 | 9.754 | 11.46 / 11.54 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 21.54 | **11.026** | 11.562 | -1.7491 | 11.026 | 10.85 / 11.22 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.83 | **10.593** | 14.412 | 0.7103 | 6.391 | 10.55 / 10.63 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.77 | **10.206** | 14.500 | 0.5696 | 3.116 | 10.32 / 10.09 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.78 | **9.998** | 19.464 | 0.7319 | -3.479 | 9.67 / 10.33 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 30.98 | **9.953** | 20.710 | 0.7677 | -6.640 | 9.79 / 10.11 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 909 | 23.46 | 24.99 | **9.903** | 35.673 | 0.0324 | 1.536 | 8.95 / 10.89 |

## [v1] `tft_lite` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.532** | Mean Station MAE: **6.407** | Median Station RMSE: **7.250**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.34 | **3.388** | 4.470 | 0.7545 | 0.903 | 3.39 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 21.68 | **3.831** | 5.147 | 0.7825 | -1.656 | 3.83 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.47 | **4.025** | 5.655 | 0.7088 | -0.155 | 4.03 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.16 | **4.062** | 5.169 | 0.7081 | 0.755 | 4.06 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.42 | **4.064** | 5.328 | 0.7325 | 0.707 | 4.06 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.99 | **4.075** | 5.306 | 0.7147 | 1.310 | 4.08 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.10 | **4.093** | 5.052 | 0.6578 | 2.355 | 4.09 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 25.53 | **4.127** | 5.676 | 0.7248 | 0.337 | 4.13 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.22 | **4.131** | 5.801 | 0.6960 | 0.627 | 4.13 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 16.36 | **4.135** | 5.909 | 0.5055 | -1.217 | 4.13 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.08 | **4.140** | 5.135 | 0.6418 | 1.979 | 4.14 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.93 | **4.169** | 5.188 | 0.7141 | 1.719 | 4.17 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.16 | **4.177** | 5.672 | 0.5216 | 1.984 | 4.18 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.96 | **4.216** | 5.736 | 0.7015 | 0.389 | 4.22 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 25.26 | **4.219** | 5.868 | 0.8016 | -1.326 | 4.22 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 65.20 | **30.409** | 52.168 | 0.6617 | -12.033 | 30.41 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 44.62 | **19.472** | 32.912 | 0.6661 | -1.657 | 19.47 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 44.85 | **18.453** | 42.335 | 0.6451 | -6.969 | 18.45 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 50.64 | **17.676** | 24.553 | 0.6063 | 12.895 | 17.68 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 36.57 | **16.560** | 27.743 | 0.3175 | 14.779 | 16.56 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 45.01 | **16.005** | 25.742 | 0.6709 | -6.058 | 16.00 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 41.11 | **15.429** | 28.707 | 0.7389 | -10.118 | 15.43 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 25.96 | **14.971** | 16.421 | -12.6687 | 14.748 | 14.97 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 31.02 | **12.495** | 14.855 | -0.3656 | 11.709 | 12.49 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.07 | **11.730** | 16.173 | 0.4622 | 5.432 | 11.73 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.90 | **11.683** | 18.721 | 0.6154 | -4.845 | 11.68 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 25.37 | **10.876** | 12.732 | -3.5631 | 10.143 | 10.88 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 43.90 | **10.710** | 14.628 | 0.7039 | 7.440 | 10.71 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 29.15 | **9.740** | 14.649 | 0.7421 | -0.706 | 9.74 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 34.36 | **9.729** | 13.321 | 0.7004 | 5.047 | 9.73 / — |

## [v1] `tft_lite` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.559** | Mean Station MAE: **6.383** | Median Station RMSE: **7.258**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.05 | **3.256** | 4.317 | 0.7684 | 0.616 | 3.39 / 3.12 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.60 | **3.937** | 5.255 | 0.7741 | -1.754 | 3.83 / 4.04 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.79 | **3.951** | 4.853 | 0.6677 | 1.578 | 4.14 / 3.73 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.08 | **4.016** | 5.019 | 0.7137 | 0.756 | 4.06 / 3.97 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.42 | **4.023** | 5.773 | 0.5241 | -1.220 | 4.13 / 3.91 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.12 | **4.027** | 5.159 | 0.5156 | 1.623 | 4.44 / 3.60 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.09 | **4.064** | 5.255 | 0.7426 | 0.623 | 4.06 / 4.06 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.47 | **4.100** | 5.605 | 0.7135 | -0.184 | 4.03 / 4.18 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.75 | **4.108** | 4.984 | 0.6678 | 2.134 | 4.09 / 4.12 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 24.84 | **4.142** | 5.601 | 0.7294 | -0.364 | 4.13 / 4.16 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.91 | **4.160** | 6.230 | 0.8155 | 1.312 | 4.31 / 4.01 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 21.09 | **4.183** | 5.397 | 0.7030 | 1.486 | 4.08 / 4.29 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.23 | **4.187** | 5.717 | 0.7012 | 0.696 | 4.13 / 4.25 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.20 | **4.227** | 5.422 | 0.7304 | 2.465 | 4.33 / 4.12 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.22 | **4.251** | 5.449 | 0.6160 | 0.271 | 4.27 / 4.24 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 60.49 | **31.640** | 56.516 | 0.6025 | -16.854 | 30.41 / 32.87 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.87 | **19.455** | 45.618 | 0.5868 | -9.623 | 18.45 / 20.48 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 40.42 | **19.337** | 35.152 | 0.6244 | -6.648 | 19.47 / 19.20 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.28 | **16.221** | 30.908 | 0.6973 | -10.902 | 15.43 / 17.02 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.35 | **16.203** | 26.721 | 0.6481 | -8.234 | 16.00 / 16.41 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 47.03 | **15.552** | 22.257 | 0.6753 | 9.426 | 17.68 / 13.40 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 24.88 | **13.729** | 14.957 | -10.2437 | 13.537 | 14.97 / 12.48 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.60 | **13.478** | 23.640 | 0.5084 | 10.541 | 16.56 / 10.33 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.82 | **11.993** | 19.745 | 0.5713 | -5.819 | 11.68 / 12.30 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.15 | **11.622** | 13.927 | -0.1998 | 10.880 | 12.49 / 10.74 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.36 | **11.006** | 15.670 | 0.4973 | 3.706 | 11.73 / 10.26 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.74 | **10.810** | 12.008 | -1.7321 | 10.005 | 12.37 / 9.17 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 26.85 | **10.354** | 18.851 | 0.7485 | -1.407 | 9.47 / 11.26 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.08 | **9.856** | 13.561 | 0.7435 | 4.644 | 10.71 / 8.98 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 24.10 | **9.690** | 11.353 | -2.6187 | 8.850 | 10.88 / 8.45 |

## [v1] `tft_lite` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.428** | Mean Station MAE: **6.305** | Median Station RMSE: **7.085**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 15.75 | **3.122** | 4.154 | 0.7830 | 0.322 | — / 3.12 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.24 | **3.602** | 4.623 | 0.5765 | 0.888 | — / 3.60 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.46 | **3.732** | 4.504 | 0.7001 | 1.114 | — / 3.73 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.48 | **3.906** | 5.626 | 0.5438 | -1.223 | — / 3.91 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.00 | **3.970** | 4.864 | 0.7197 | 0.757 | — / 3.97 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 472 | 21.59 | 22.27 | **4.007** | 5.758 | 0.8423 | 0.676 | — / 4.01 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.53 | **4.044** | 5.362 | 0.7656 | -1.852 | — / 4.04 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.75 | **4.064** | 5.179 | 0.7524 | 0.536 | — / 4.06 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.79 | **4.076** | 5.071 | 0.6674 | 2.339 | — / 4.08 |
| `OPENAQ_6326620` | At Nong Lu Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 56 | 19.80 | 20.64 | **4.102** | 5.149 | 0.8469 | 0.841 | — / 4.10 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 23.09 | **4.117** | 5.169 | 0.7480 | 2.473 | — / 4.12 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.39 | **4.124** | 4.914 | 0.6777 | 1.911 | — / 4.12 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.12 | **4.158** | 5.523 | 0.7342 | -1.080 | — / 4.16 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.48 | **4.176** | 5.553 | 0.7183 | -0.213 | — / 4.18 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 23.71 | **4.190** | 5.239 | 0.7250 | 1.273 | — / 4.19 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 55.78 | **32.872** | 60.553 | 0.5431 | -21.676 | — / 32.87 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.83 | **20.478** | 48.743 | 0.5270 | -12.334 | — / 20.48 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 36.15 | **19.199** | 37.297 | 0.5829 | -11.732 | — / 19.20 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 39.44 | **17.018** | 32.975 | 0.6554 | -11.691 | — / 17.02 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 41.62 | **16.410** | 27.705 | 0.6246 | -10.500 | — / 16.41 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 43.38 | **13.400** | 19.657 | 0.7457 | 5.909 | — / 13.40 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 23.80 | **12.479** | 13.324 | -7.8612 | 12.319 | — / 12.48 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.75 | **12.300** | 20.710 | 0.5273 | -6.785 | — / 12.30 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 27.04 | **11.260** | 20.411 | 0.7165 | -1.777 | — / 11.26 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 29.26 | **10.737** | 12.917 | -0.0317 | 10.037 | — / 10.74 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 28.55 | **10.329** | 18.533 | 0.7003 | 6.211 | — / 10.33 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 24.62 | **10.263** | 15.134 | 0.5331 | 1.932 | — / 10.26 |
| `OPENAQ_225609` | Nakhonsawan Irrigation Project | ภาคกลางและตะวันตก | 132 | 34.16 | 31.26 | **10.070** | 13.407 | 0.4150 | -2.896 | — / 10.07 |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 477 | 27.10 | 19.98 | **9.422** | 14.208 | 0.4381 | -7.119 | — / 9.42 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 28.08 | **9.329** | 14.425 | 0.7527 | -2.135 | — / 9.33 |

## [v1] `tft_lite` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.383** | Mean Station MAE: **6.318** | Median Station RMSE: **7.020**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.19 | **3.185** | 4.014 | 0.2689 | 1.733 | 3.20 / 3.17 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 15.66 | **3.358** | 4.347 | 0.7651 | 0.224 | 3.35 / 3.36 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.18 | **3.380** | 4.593 | 0.8065 | 0.443 | 3.43 / 3.32 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.83 | **3.567** | 4.806 | 0.5796 | 0.327 | 3.61 / 3.52 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.00 | **3.920** | 5.051 | 0.6836 | 1.487 | 3.95 / 3.89 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.96 | **3.961** | 4.898 | 0.6791 | 1.343 | 3.91 / 4.01 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 20.51 | **3.997** | 5.195 | 0.7247 | 0.905 | 3.98 / 4.01 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.38 | **4.086** | 5.440 | 0.7579 | -1.982 | 4.07 / 4.10 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.46 | **4.093** | 4.975 | 0.6508 | 1.242 | 4.07 / 4.12 |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 977 | 20.32 | 20.96 | **4.169** | 5.382 | 0.7595 | 0.639 | 4.17 / 4.17 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.72 | **4.173** | 5.246 | 0.6872 | 1.400 | 4.19 / 4.16 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 23.47 | **4.210** | 6.337 | 0.8091 | 1.867 | 4.20 / 4.22 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.15 | **4.214** | 5.731 | 0.6998 | 0.617 | 4.25 / 4.17 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.55 | **4.218** | 5.404 | 0.7278 | 0.088 | 4.18 / 4.25 |
| `OPENAQ_368405` | Bang Khae Phirom Park | ภาคกลางและตะวันตก | 936 | 16.45 | 18.95 | **4.254** | 5.566 | 0.5881 | 2.507 | 4.26 / 4.25 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.59 | **33.949** | 61.065 | 0.5359 | -21.756 | 33.66 / 34.24 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.75 | **20.398** | 47.916 | 0.5442 | -10.741 | 20.44 / 20.35 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 39.30 | **18.769** | 35.061 | 0.6263 | -7.768 | 18.33 / 19.22 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 41.96 | **16.059** | 26.811 | 0.6457 | -9.625 | 15.79 / 16.34 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 38.19 | **15.831** | 30.392 | 0.7073 | -12.991 | 15.79 / 15.87 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 25.34 | **14.191** | 15.752 | -11.4704 | 14.000 | 14.36 / 14.02 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.39 | **12.931** | 21.687 | 0.5863 | 11.332 | 13.01 / 12.85 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.86 | **12.578** | 20.934 | 0.5181 | -6.781 | 12.61 / 12.54 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 31.20 | **12.575** | 14.498 | -0.3003 | 11.934 | 12.60 / 12.55 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.12 | **12.453** | 19.104 | 0.7608 | 4.519 | 12.22 / 12.69 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.69 | **10.552** | 15.108 | 0.5327 | 3.034 | 10.59 / 10.51 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.94 | **10.500** | 21.128 | 0.6841 | -3.319 | 10.22 / 10.79 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 27.10 | **10.292** | 15.747 | 0.7036 | -2.929 | 10.32 / 10.26 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 33.70 | **9.994** | 13.513 | 0.6962 | 4.123 | 10.02 / 9.97 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.50 | **9.617** | 11.816 | -0.2840 | -8.790 | 10.09 / 9.15 |

## [v2] `ir_hybrid` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.271** | Mean Station MAE: **6.129** | Median Station RMSE: **6.999**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.51 | **2.680** | 3.545 | 0.4411 | 1.065 | 2.68 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 14.96 | **3.470** | 4.559 | 0.7447 | -0.481 | 3.47 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.03 | **3.657** | 5.016 | 0.5753 | 1.387 | 3.66 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.02 | **3.754** | 5.075 | 0.7468 | 0.330 | 3.75 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 18.05 | **3.847** | 5.002 | 0.6602 | 1.947 | 3.85 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.06 | **3.851** | 5.085 | 0.7175 | -0.348 | 3.85 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.43 | **3.888** | 5.188 | 0.7464 | 0.717 | 3.89 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.71 | **3.889** | 4.970 | 0.7376 | 1.493 | 3.89 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.80 | **3.904** | 4.914 | 0.6762 | 2.050 | 3.90 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.99 | **3.913** | 5.461 | 0.7334 | 2.133 | 3.91 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.21 | **3.921** | 5.483 | 0.7284 | 0.621 | 3.92 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.13 | **3.935** | 5.340 | 0.6597 | 1.558 | 3.94 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.77 | **3.962** | 5.539 | 0.7206 | 0.147 | 3.96 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 21.00 | **3.978** | 5.310 | 0.7143 | 1.313 | 3.98 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.39 | **4.057** | 5.589 | 0.7167 | -0.183 | 4.06 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.55 | **32.049** | 58.089 | 0.5805 | -18.687 | 32.05 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 42.40 | **20.010** | 46.860 | 0.5652 | -9.413 | 20.01 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 36.01 | **18.058** | 36.516 | 0.5889 | -10.264 | 18.06 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 40.87 | **16.954** | 29.767 | 0.5599 | -10.197 | 16.95 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.07 | **15.511** | 29.692 | 0.7206 | -11.162 | 15.51 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 48.46 | **14.852** | 22.146 | 0.6797 | 10.716 | 14.85 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.65 | **12.239** | 20.568 | 0.5358 | -7.096 | 12.24 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 31.24 | **11.803** | 21.681 | 0.5831 | 9.447 | 11.80 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.59 | **11.161** | 13.263 | -0.0886 | 10.271 | 11.16 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 25.40 | **10.411** | 15.029 | 0.5356 | 2.764 | 10.41 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.75 | **10.166** | 15.891 | 0.6965 | -2.105 | 10.17 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 25.39 | **9.972** | 19.390 | 0.7230 | -2.329 | 9.97 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 41.34 | **9.640** | 13.424 | 0.7507 | 4.874 | 9.64 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 32.21 | **9.364** | 19.060 | 0.8012 | -5.363 | 9.36 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 19.86 | **9.349** | 9.877 | -1.0940 | 9.349 | 9.35 / — |

## [v2] `ir_hybrid` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.425** | Mean Station MAE: **6.292** | Median Station RMSE: **7.111**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.45 | **3.222** | 4.236 | 0.1857 | 1.993 | 2.68 / 3.77 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 15.61 | **3.453** | 4.461 | 0.7527 | 0.171 | 3.47 / 3.44 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.34 | **3.835** | 5.288 | 0.4910 | 1.842 | 3.66 / 4.02 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.17 | **3.954** | 5.247 | 0.6586 | 1.657 | 3.94 / 3.97 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.54 | **3.972** | 4.999 | 0.7369 | 1.361 | 3.89 / 4.06 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.56 | **3.973** | 5.099 | 0.7044 | 0.236 | 3.85 / 4.10 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.21 | **3.976** | 5.420 | 0.7315 | 0.677 | 3.92 / 4.03 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.52 | **3.987** | 4.934 | 0.6744 | 1.907 | 3.90 / 4.07 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.75 | **4.005** | 5.505 | 0.7235 | 0.094 | 3.96 / 4.05 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.29 | **4.017** | 5.291 | 0.4550 | 2.334 | 4.12 / 3.90 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.40 | **4.038** | 5.220 | 0.7296 | 0.832 | 3.75 / 4.33 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.16 | **4.053** | 5.243 | 0.7438 | 0.696 | 3.89 / 4.22 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.37 | **4.063** | 5.083 | 0.6355 | 2.151 | 3.85 / 4.31 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.14 | **4.078** | 5.445 | 0.6946 | 0.554 | 4.08 / 4.07 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.54 | **4.136** | 5.859 | 0.5097 | -1.094 | 4.32 / 3.95 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 59.00 | **33.744** | 60.008 | 0.5519 | -18.344 | 32.05 / 35.44 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.66 | **20.011** | 46.591 | 0.5690 | -9.829 | 20.01 / 20.01 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.79 | **18.836** | 36.795 | 0.5885 | -10.281 | 18.06 / 19.63 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.19 | **16.551** | 28.314 | 0.6049 | -9.398 | 16.95 / 16.13 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.61 | **16.319** | 31.136 | 0.6928 | -11.571 | 15.51 / 17.13 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 47.17 | **14.181** | 21.643 | 0.6930 | 9.562 | 14.85 / 13.50 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.95 | **12.030** | 20.133 | 0.5543 | -6.690 | 12.24 / 11.82 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.08 | **11.672** | 21.074 | 0.6093 | 9.023 | 11.80 / 11.54 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.33 | **10.970** | 15.516 | 0.5071 | 3.671 | 10.41 / 11.54 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.17 | **10.796** | 12.950 | -0.0374 | 9.896 | 11.16 / 10.43 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.68 | **10.497** | 20.420 | 0.7049 | -2.580 | 9.97 / 11.03 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.27 | **10.287** | 13.086 | -0.5747 | -10.021 | 11.49 / 9.09 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.30 | **10.179** | 13.978 | 0.7275 | 5.861 | 9.64 / 10.73 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 28.03 | **9.852** | 15.187 | 0.7244 | -2.001 | 10.17 / 9.54 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 33.88 | **9.230** | 10.282 | -1.0029 | 8.146 | 9.16 / 9.30 |

## [v2] `ir_hybrid` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.562** | Mean Station MAE: **6.448** | Median Station RMSE: **7.151**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.27 | **3.437** | 4.358 | 0.7611 | 0.839 | — / 3.44 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.39 | **3.765** | 4.829 | -0.0804 | 2.920 | — / 3.77 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 380 | 15.12 | 17.37 | **3.898** | 5.077 | 0.4852 | 2.254 | — / 3.90 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.40 | **3.949** | 5.590 | 0.5497 | -1.300 | — / 3.95 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.21 | **3.974** | 5.147 | 0.6573 | 1.760 | — / 3.97 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.67 | **4.018** | 5.555 | 0.3885 | 2.311 | — / 4.02 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.21 | **4.032** | 5.354 | 0.7346 | 0.735 | — / 4.03 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.73 | **4.048** | 5.472 | 0.7265 | 0.040 | — / 4.05 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.38 | **4.057** | 5.027 | 0.7361 | 1.226 | — / 4.06 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 19.61 | **4.072** | 5.481 | 0.6905 | 0.028 | — / 4.07 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.25 | **4.072** | 4.954 | 0.6725 | 1.763 | — / 4.07 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.06 | **4.097** | 5.114 | 0.6901 | 0.827 | — / 4.10 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 17.97 | **4.148** | 5.873 | 0.8079 | -1.141 | — / 4.15 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.16 | **4.161** | 5.499 | 0.7535 | -2.223 | — / 4.16 |
| `OPENAQ_5545` | Chulalongkorn Hospital | ภาคกลางและตะวันตก | 458 | 22.57 | 23.95 | **4.175** | 5.212 | 0.7183 | 1.385 | — / 4.17 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 59.46 | **35.438** | 61.867 | 0.5231 | -18.001 | — / 35.44 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 40.91 | **20.012** | 46.315 | 0.5729 | -10.254 | — / 20.01 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.59 | **19.629** | 37.076 | 0.5878 | -10.299 | — / 19.63 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 39.15 | **17.133** | 32.524 | 0.6648 | -11.983 | — / 17.13 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 43.56 | **16.131** | 26.717 | 0.6509 | -8.565 | — / 16.13 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 45.86 | **13.501** | 21.121 | 0.7065 | 8.392 | — / 13.50 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 28.24 | **11.823** | 19.693 | 0.5726 | -6.288 | — / 11.82 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.29 | **11.543** | 16.001 | 0.4780 | 4.602 | — / 11.54 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.93 | **11.538** | 20.436 | 0.6355 | 8.589 | — / 11.54 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.98 | **11.034** | 21.422 | 0.6877 | -2.836 | — / 11.03 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 43.27 | **10.730** | 14.522 | 0.7034 | 6.869 | — / 10.73 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 39.93 | **10.450** | 12.146 | -0.6832 | 10.134 | — / 10.45 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.74 | **10.426** | 12.624 | 0.0145 | 9.515 | — / 10.43 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 24.88 | **10.311** | 12.312 | -3.2448 | 9.600 | — / 10.31 |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 420 | 10.85 | 20.09 | **9.891** | 10.882 | -4.8688 | 9.237 | — / 9.89 |

## [v2] `ir_hybrid` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.485** | Mean Station MAE: **6.335** | Median Station RMSE: **7.085**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.62 | **3.306** | 4.435 | 0.1075 | 1.164 | 3.33 / 3.28 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.93 | **3.687** | 4.626 | 0.7137 | 1.316 | 3.65 / 3.73 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.38 | **3.766** | 4.676 | 0.7282 | 1.940 | 3.79 / 3.75 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.46 | **3.883** | 4.955 | 0.7209 | 0.137 | 3.90 / 3.87 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.48 | **3.961** | 5.241 | 0.6560 | 0.110 | 3.94 / 3.98 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.92 | **3.989** | 5.261 | 0.7462 | 2.187 | 3.96 / 4.02 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.66 | **4.004** | 5.285 | 0.7715 | -1.698 | 4.01 / 3.99 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 21.13 | **4.006** | 5.273 | 0.7165 | 1.525 | 3.99 / 4.02 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.41 | **4.016** | 4.993 | 0.7375 | 1.233 | 4.03 / 4.00 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.19 | **4.019** | 5.100 | 0.6775 | 1.679 | 3.99 / 4.05 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.94 | **4.046** | 5.237 | 0.5009 | 1.442 | 4.03 / 4.06 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.47 | **4.067** | 5.524 | 0.7216 | -0.189 | 4.05 / 4.08 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.20 | **4.087** | 5.003 | 0.6469 | 1.991 | 4.04 / 4.14 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.07 | **4.096** | 5.920 | 0.4995 | -0.563 | 4.15 / 4.04 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.34 | **4.136** | 5.370 | 0.6270 | -0.609 | 4.07 / 4.21 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.59 | **36.368** | 63.907 | 0.4917 | -20.757 | 35.50 / 37.24 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 42.22 | **21.085** | 49.161 | 0.5201 | -9.271 | 20.91 / 21.27 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.17 | **19.304** | 37.975 | 0.5616 | -10.897 | 18.89 / 19.73 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 41.42 | **16.567** | 28.376 | 0.6032 | -10.162 | 16.20 / 16.95 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.22 | **15.809** | 30.019 | 0.7144 | -9.959 | 15.83 / 15.79 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.56 | **12.105** | 20.432 | 0.5409 | -7.081 | 12.09 / 12.12 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.97 | **12.031** | 19.796 | 0.7431 | 4.364 | 11.80 / 12.26 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.85 | **11.956** | 21.220 | 0.6039 | 9.793 | 12.02 / 11.89 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.53 | **11.315** | 13.413 | -0.1130 | 10.264 | 11.30 / 11.33 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 42.84 | **11.001** | 14.613 | 0.7022 | 6.406 | 10.91 / 11.09 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.33 | **10.453** | 15.161 | 0.5294 | 2.668 | 10.46 / 10.45 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.27 | **10.150** | 12.680 | -0.4787 | -10.019 | 10.82 / 9.48 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.92 | **9.938** | 19.409 | 0.7334 | -3.335 | 9.60 / 10.28 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 34.63 | **9.782** | 10.897 | -1.2500 | 8.894 | 9.87 / 9.69 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 33.40 | **9.723** | 13.727 | 0.6865 | 3.824 | 9.77 / 9.68 |

## [v2] `ir_pinball` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.253** | Mean Station MAE: **6.133** | Median Station RMSE: **6.913**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.65 | **3.226** | 4.222 | 0.7810 | 0.207 | 3.23 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 16.19 | **3.310** | 4.592 | 0.0626 | 1.743 | 3.31 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 22.99 | **3.774** | 5.000 | 0.7542 | 0.304 | 3.77 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.37 | **3.792** | 5.211 | 0.5415 | 1.724 | 3.79 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.70 | **3.826** | 5.312 | 0.7477 | 1.851 | 3.83 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.75 | **3.833** | 5.008 | 0.7260 | 0.342 | 3.83 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.33 | **3.835** | 5.042 | 0.7425 | 0.645 | 3.83 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.85 | **3.844** | 4.790 | 0.6884 | 1.752 | 3.84 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.01 | **3.854** | 5.110 | 0.6884 | 1.441 | 3.85 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.33 | **3.854** | 4.779 | 0.6937 | 1.580 | 3.85 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 16.40 | **3.887** | 5.068 | 0.5107 | 1.590 | 3.89 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.10 | **3.917** | 5.301 | 0.6383 | -0.901 | 3.92 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 24.48 | **3.998** | 5.396 | 0.6421 | 0.018 | 4.00 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.25 | **4.010** | 4.977 | 0.7370 | 1.039 | 4.01 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 23.07 | **4.058** | 5.271 | 0.7382 | 0.361 | 4.06 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 65.60 | **33.366** | 56.597 | 0.6018 | -11.633 | 33.37 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 42.95 | **19.687** | 45.902 | 0.5828 | -8.866 | 19.69 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 38.00 | **17.839** | 34.898 | 0.6245 | -8.278 | 17.84 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 41.01 | **16.963** | 28.257 | 0.6034 | -10.051 | 16.96 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 49.19 | **15.502** | 23.622 | 0.6356 | 11.447 | 15.50 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 45.48 | **13.838** | 25.058 | 0.8010 | -5.755 | 13.84 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.42 | **13.553** | 24.512 | 0.4672 | 10.628 | 13.55 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.83 | **12.183** | 20.621 | 0.5334 | -6.920 | 12.18 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 26.50 | **11.992** | 14.132 | -4.6218 | 11.266 | 11.99 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.17 | **11.639** | 13.343 | -0.1018 | 10.855 | 11.64 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 25.04 | **10.252** | 14.954 | 0.5402 | 2.409 | 10.25 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.34 | **9.784** | 14.742 | 0.6330 | 6.036 | 9.78 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 28.62 | **9.739** | 12.660 | 0.0675 | -8.109 | 9.74 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 24.55 | **9.235** | 18.535 | 0.7469 | -3.164 | 9.23 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 28.03 | **9.216** | 13.859 | 0.7691 | -1.823 | 9.22 / — |

## [v2] `ir_pinball` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.352** | Mean Station MAE: **6.232** | Median Station RMSE: **6.987**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 15.80 | **3.222** | 4.166 | 0.7843 | 0.365 | 3.23 / 3.22 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.39 | **3.399** | 4.886 | -0.0833 | 1.929 | 3.31 / 3.49 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.54 | **3.761** | 5.186 | 0.7534 | 1.807 | 3.83 / 3.69 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.31 | **3.762** | 5.094 | 0.5277 | 1.812 | 3.79 / 3.73 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.03 | **3.855** | 5.029 | 0.6863 | 1.518 | 3.85 / 3.85 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.95 | **3.918** | 5.076 | 0.7072 | 0.624 | 3.83 / 4.00 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.43 | **3.988** | 5.165 | 0.7353 | 0.865 | 3.77 / 4.21 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.55 | **3.996** | 4.911 | 0.6774 | 1.935 | 3.85 / 4.14 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.52 | **4.001** | 4.968 | 0.7401 | 1.334 | 4.01 / 3.99 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.76 | **4.014** | 5.242 | 0.6446 | -0.185 | 3.92 / 4.11 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.45 | **4.072** | 5.012 | 0.6455 | 2.234 | 3.84 / 4.34 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.09 | **4.084** | 5.233 | 0.7447 | 0.630 | 4.06 / 4.11 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 20.88 | **4.087** | 5.403 | 0.7022 | 1.273 | 3.83 / 4.34 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.96 | **4.108** | 5.592 | 0.7148 | 0.303 | 4.13 / 4.08 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.35 | **4.142** | 5.608 | 0.7125 | 0.811 | 4.23 / 4.05 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 60.12 | **33.884** | 59.390 | 0.5610 | -17.231 | 33.37 / 34.40 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 40.71 | **19.818** | 46.974 | 0.5619 | -10.783 | 19.69 / 19.95 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.59 | **19.660** | 38.054 | 0.5598 | -10.486 | 17.84 / 21.51 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 41.04 | **17.289** | 28.920 | 0.5878 | -10.544 | 16.96 / 17.63 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 41.34 | **15.493** | 29.145 | 0.7308 | -9.846 | 13.84 / 17.16 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.54 | **14.124** | 21.860 | 0.6868 | 7.932 | 15.50 / 12.73 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.54 | **12.430** | 22.247 | 0.5646 | 9.479 | 13.55 / 11.28 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.52 | **12.026** | 20.415 | 0.5417 | -7.121 | 12.18 / 11.87 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.11 | **11.687** | 13.476 | -0.1234 | 10.838 | 11.64 / 11.74 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 25.03 | **10.482** | 12.541 | -3.4157 | 9.773 | 11.99 / 8.90 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.35 | **10.401** | 15.021 | 0.5380 | 2.695 | 10.25 / 10.55 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.10 | **10.083** | 20.614 | 0.6993 | -4.161 | 9.23 / 10.95 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.18 | **9.525** | 12.269 | -0.3843 | -9.108 | 10.32 / 8.72 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 32.53 | **9.467** | 14.168 | 0.6660 | 2.954 | 9.78 / 9.13 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 33.54 | **9.376** | 20.103 | 0.7811 | -4.088 | 9.04 / 9.71 |

## [v2] `ir_pinball` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.422** | Mean Station MAE: **6.346** | Median Station RMSE: **7.037**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 15.96 | **3.218** | 4.108 | 0.7878 | 0.528 | — / 3.22 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 16.58 | **3.488** | 5.164 | -0.2354 | 2.116 | — / 3.49 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.37 | **3.693** | 5.049 | 0.7596 | 1.760 | — / 3.69 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.26 | **3.731** | 4.970 | 0.5105 | 1.903 | — / 3.73 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.05 | **3.855** | 4.943 | 0.6839 | 1.599 | — / 3.85 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 472 | 21.59 | 22.72 | **3.954** | 5.439 | 0.8594 | 1.130 | — / 3.95 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 20.37 | **3.955** | 5.286 | 0.7121 | 0.782 | — / 3.96 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.78 | **3.992** | 4.960 | 0.7431 | 1.634 | — / 3.99 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.15 | **4.004** | 5.144 | 0.6864 | 0.909 | — / 4.00 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.52 | **4.054** | 5.409 | 0.7292 | 1.036 | — / 4.05 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 17.90 | **4.057** | 5.764 | 0.8149 | -1.218 | — / 4.06 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.30 | **4.065** | 5.386 | 0.7472 | -0.898 | — / 4.07 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 15.91 | **4.081** | 5.748 | 0.5238 | -1.789 | — / 4.08 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.05 | **4.084** | 5.442 | 0.7586 | -2.331 | — / 4.08 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.18 | **4.084** | 5.490 | 0.7246 | 0.492 | — / 4.08 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 54.63 | **34.403** | 62.058 | 0.5202 | -22.829 | — / 34.40 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 35.15 | **21.514** | 41.020 | 0.4955 | -12.736 | — / 21.51 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 38.42 | **19.951** | 48.044 | 0.5405 | -12.740 | — / 19.95 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 41.06 | **17.628** | 29.595 | 0.5716 | -11.057 | — / 17.63 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 37.17 | **17.160** | 32.749 | 0.6601 | -13.965 | — / 17.16 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.83 | **12.727** | 19.914 | 0.7390 | 4.369 | — / 12.73 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.21 | **11.871** | 20.208 | 0.5500 | -7.321 | — / 11.87 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.05 | **11.737** | 13.611 | -0.1454 | 10.821 | — / 11.74 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.64 | **11.283** | 19.667 | 0.6625 | 8.305 | — / 11.28 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.63 | **10.951** | 22.542 | 0.6542 | -5.179 | — / 10.95 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 25.67 | **10.555** | 15.090 | 0.5358 | 2.989 | — / 10.55 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 39.62 | **9.901** | 13.829 | 0.7310 | 3.215 | — / 9.90 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 30.56 | **9.712** | 21.811 | 0.7449 | -7.111 | — / 9.71 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 47.68 | **9.443** | 14.215 | 0.7852 | 5.135 | — / 9.44 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 19.88 | **9.355** | 9.895 | -0.9238 | 9.355 | — / 9.36 |

## [v2] `ir_pinball` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.446** | Mean Station MAE: **6.338** | Median Station RMSE: **7.130**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 15.11 | **3.320** | 4.318 | 0.7683 | -0.326 | 3.31 / 3.33 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.61 | **3.968** | 5.415 | 0.7311 | 1.874 | 3.89 / 4.05 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.41 | **4.040** | 5.279 | 0.6544 | 1.897 | 4.09 / 3.99 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.29 | **4.050** | 5.056 | 0.6582 | 1.674 | 3.98 / 4.12 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.00 | **4.106** | 5.216 | 0.6162 | 1.790 | 4.01 / 4.21 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.97 | **4.132** | 5.386 | 0.7627 | -1.389 | 4.16 / 4.11 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 16.54 | **4.174** | 5.438 | 0.6639 | -0.788 | 4.21 / 4.14 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.44 | **4.178** | 5.379 | 0.7303 | 0.977 | 4.17 / 4.18 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.22 | **4.181** | 5.656 | 0.7147 | -0.463 | 4.19 / 4.17 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 21.25 | **4.214** | 5.692 | 0.6695 | 1.647 | 4.19 / 4.24 |
| `OPENAQ_225629` | Department of Disease Control | ภาคกลางและตะวันตก | 963 | 16.95 | 18.85 | **4.238** | 5.410 | 0.7708 | 1.902 | 4.20 / 4.28 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.06 | **4.239** | 5.831 | 0.6899 | -0.600 | 4.26 / 4.22 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.59 | **4.253** | 5.725 | 0.7003 | 1.058 | 4.26 / 4.25 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.25 | **4.259** | 5.706 | 0.5922 | -0.112 | 4.28 / 4.24 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.68 | **4.278** | 5.333 | 0.7004 | 1.495 | 4.27 / 4.29 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.10 | **35.154** | 63.086 | 0.5047 | -23.247 | 34.71 / 35.59 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.71 | **21.075** | 49.597 | 0.5116 | -9.784 | 21.08 / 21.07 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 38.40 | **18.812** | 35.970 | 0.6067 | -8.668 | 18.32 / 19.32 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 38.90 | **16.396** | 31.330 | 0.6889 | -12.280 | 16.38 / 16.41 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.70 | **16.208** | 27.371 | 0.6307 | -8.881 | 15.92 / 16.51 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.32 | **12.286** | 20.556 | 0.5353 | -7.316 | 12.29 / 12.28 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.53 | **12.008** | 14.454 | -0.2924 | 11.259 | 12.29 / 11.72 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 43.15 | **11.834** | 18.639 | 0.7723 | 5.547 | 11.88 / 11.79 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.72 | **11.591** | 21.208 | 0.6043 | 8.662 | 11.66 / 11.52 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.01 | **11.121** | 15.049 | 0.6841 | 6.573 | 11.11 / 11.13 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.00 | **10.529** | 14.975 | 0.5409 | 3.341 | 10.65 / 10.40 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.24 | **10.490** | 11.947 | -0.6410 | 10.260 | 10.42 / 10.56 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.66 | **10.095** | 20.846 | 0.6925 | -4.593 | 9.63 / 10.57 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 34.25 | **10.066** | 14.051 | 0.6715 | 4.676 | 10.01 / 10.13 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 909 | 23.46 | 24.17 | **9.677** | 35.551 | 0.0390 | 0.713 | 8.83 / 10.56 |

## [v2] `lag_gbdt` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.293** | Mean Station MAE: **6.134** | Median Station RMSE: **6.952**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.65 | **3.003** | 3.908 | 0.8123 | 1.208 | 3.00 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.17 | **3.331** | 4.675 | 0.8046 | 1.320 | 3.33 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.46 | **3.378** | 5.131 | 0.6085 | 1.276 | 3.38 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 24.42 | **3.421** | 4.778 | 0.7194 | -0.038 | 3.42 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.51 | **3.469** | 4.800 | 0.7251 | 0.938 | 3.47 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.81 | **3.504** | 4.750 | 0.7874 | 0.100 | 3.50 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.95 | **3.549** | 4.830 | 0.6997 | -0.057 | 3.55 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 20.05 | **3.665** | 5.320 | 0.7423 | 0.430 | 3.67 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.71 | **3.703** | 4.835 | 0.7461 | 1.471 | 3.70 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.52 | **3.710** | 4.915 | 0.7626 | 0.835 | 3.71 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.69 | **3.721** | 4.874 | 0.5989 | 2.050 | 3.72 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.76 | **3.744** | 4.903 | 0.7374 | 1.352 | 3.74 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.90 | **3.793** | 4.998 | 0.6650 | 2.151 | 3.79 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.96 | **3.827** | 5.498 | 0.7270 | 1.366 | 3.83 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.46 | **3.848** | 5.413 | 0.7342 | -0.110 | 3.85 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 54.12 | **32.774** | 60.254 | 0.5487 | -23.112 | 32.77 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 39.58 | **21.725** | 50.088 | 0.5032 | -12.233 | 21.73 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 33.86 | **21.638** | 41.776 | 0.4620 | -12.413 | 21.64 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 36.45 | **18.781** | 36.616 | 0.5751 | -14.781 | 18.78 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 42.92 | **17.180** | 28.501 | 0.5965 | -8.140 | 17.18 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 27.35 | **12.189** | 21.047 | 0.5139 | -7.396 | 12.19 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 39.35 | **12.121** | 20.249 | 0.7322 | 1.610 | 12.12 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 24.57 | **11.455** | 22.821 | 0.6163 | -3.143 | 11.46 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 27.57 | **11.366** | 15.984 | 0.4747 | 4.938 | 11.37 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 27.13 | **11.163** | 18.865 | 0.6844 | 5.338 | 11.16 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.17 | **10.791** | 16.654 | 0.6666 | -2.688 | 10.79 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 39.63 | **10.092** | 11.332 | -0.4888 | 9.471 | 10.09 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 28.15 | **10.079** | 11.950 | 0.1162 | 8.838 | 10.08 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 31.79 | **9.897** | 13.748 | 0.6809 | 2.485 | 9.90 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 30.04 | **9.523** | 22.514 | 0.7226 | -7.538 | 9.52 / — |

## [v2] `lag_gbdt` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.297** | Mean Station MAE: **6.286** | Median Station RMSE: **7.022**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.71 | **3.034** | 3.974 | 0.8037 | 1.280 | 3.00 / 3.06 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.31 | **3.450** | 4.727 | 0.7950 | 1.577 | 3.33 / 3.58 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.58 | **3.466** | 4.643 | 0.7327 | 1.065 | 3.47 / 3.46 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.62 | **3.477** | 5.074 | 0.6165 | 1.478 | 3.38 / 3.58 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.19 | **3.510** | 4.843 | 0.7063 | -0.176 | 3.42 / 3.60 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.90 | **3.602** | 4.820 | 0.7834 | 0.433 | 3.50 / 3.70 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.17 | **3.638** | 4.833 | 0.6979 | 0.225 | 3.55 / 3.73 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.75 | **3.748** | 4.894 | 0.5641 | 2.249 | 3.72 / 3.78 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.72 | **3.760** | 4.840 | 0.7338 | 1.395 | 3.74 / 3.78 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.31 | **3.830** | 5.346 | 0.7393 | 0.650 | 3.67 / 4.00 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.83 | **3.848** | 4.973 | 0.7316 | 1.624 | 3.70 / 3.99 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.62 | **3.859** | 4.987 | 0.7533 | 1.054 | 3.71 / 4.01 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.95 | **3.874** | 5.490 | 0.7244 | 1.409 | 3.83 / 3.92 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.57 | **3.911** | 5.061 | 0.7362 | 0.987 | 3.96 / 3.86 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.73 | **3.917** | 5.578 | 0.5557 | -0.901 | 3.90 / 3.93 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 51.31 | **35.207** | 64.587 | 0.4809 | -26.037 | 32.77 / 37.64 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 38.36 | **22.590** | 52.175 | 0.4595 | -13.129 | 21.73 / 23.47 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.39 | **22.528** | 43.188 | 0.4330 | -13.677 | 21.64 / 23.43 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 35.72 | **19.314** | 37.710 | 0.5494 | -15.461 | 18.78 / 19.85 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.55 | **17.892** | 29.757 | 0.5636 | -9.030 | 17.18 / 18.64 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.03 | **12.441** | 20.969 | 0.7118 | 0.425 | 12.12 / 12.76 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.49 | **12.089** | 20.860 | 0.5215 | -7.151 | 12.19 / 11.99 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.80 | **11.827** | 23.540 | 0.6079 | -3.459 | 11.46 / 12.21 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.67 | **11.485** | 16.056 | 0.4722 | 5.010 | 11.37 / 11.61 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 26.93 | **11.271** | 19.052 | 0.6807 | 4.870 | 11.16 / 11.38 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.81 | **10.859** | 17.089 | 0.6510 | -3.223 | 10.79 / 10.93 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 32.08 | **10.375** | 14.267 | 0.6614 | 2.505 | 9.90 / 10.88 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.09 | **10.073** | 11.872 | 0.1281 | 8.815 | 10.08 / 10.07 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.51 | **9.973** | 11.291 | -0.4659 | 9.535 | 10.09 / 9.85 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 29.73 | **9.824** | 23.858 | 0.6917 | -7.890 | 9.52 / 10.13 |

## [v2] `lag_gbdt` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.351** | Mean Station MAE: **6.426** | Median Station RMSE: **7.064**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.78 | **3.065** | 4.040 | 0.7948 | 1.355 | — / 3.06 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.65 | **3.462** | 4.472 | 0.7413 | 1.197 | — / 3.46 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.46 | **3.575** | 4.782 | 0.7843 | 1.847 | — / 3.58 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 19.78 | **3.581** | 5.014 | 0.6249 | 1.690 | — / 3.58 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.95 | **3.601** | 4.908 | 0.6923 | -0.318 | — / 3.60 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.99 | **3.701** | 4.891 | 0.7792 | 0.774 | — / 3.70 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.40 | **3.728** | 4.835 | 0.6960 | 0.511 | — / 3.73 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.68 | **3.776** | 4.775 | 0.7298 | 1.438 | — / 3.78 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.81 | **3.776** | 4.914 | 0.5216 | 2.456 | — / 3.78 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 20.07 | **3.856** | 5.101 | 0.7319 | 0.485 | — / 3.86 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.93 | **3.921** | 5.482 | 0.7218 | 1.452 | — / 3.92 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.90 | **3.931** | 5.626 | 0.5438 | -0.804 | — / 3.93 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.85 | **3.988** | 5.256 | 0.7748 | -0.527 | — / 3.99 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.95 | **3.994** | 5.107 | 0.7170 | 1.777 | — / 3.99 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.56 | **3.996** | 5.373 | 0.7363 | 0.871 | — / 4.00 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 48.50 | **37.639** | 68.647 | 0.4129 | -28.962 | — / 37.64 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 37.12 | **23.473** | 54.224 | 0.4146 | -14.043 | — / 23.47 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 32.92 | **23.435** | 44.580 | 0.4041 | -14.965 | — / 23.43 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 34.99 | **19.850** | 38.780 | 0.5234 | -16.146 | — / 19.85 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.16 | **18.635** | 31.010 | 0.5297 | -9.957 | — / 18.64 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 36.69 | **12.764** | 21.673 | 0.6909 | -0.776 | — / 12.76 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.03 | **12.208** | 24.252 | 0.5998 | -3.783 | — / 12.21 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.62 | **11.990** | 20.674 | 0.5290 | -6.909 | — / 11.99 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 27.77 | **11.606** | 16.129 | 0.4697 | 5.084 | — / 11.61 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 26.73 | **11.381** | 19.241 | 0.6769 | 4.391 | — / 11.38 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 459 | 30.21 | 26.45 | **10.927** | 17.515 | 0.6354 | -3.761 | — / 10.93 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 32.39 | **10.880** | 14.794 | 0.6413 | 2.526 | — / 10.88 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 29.43 | **10.127** | 25.138 | 0.6612 | -8.243 | — / 10.13 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 28.02 | **10.066** | 11.792 | 0.1402 | 8.791 | — / 10.07 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 43.70 | **9.924** | 13.982 | 0.7922 | 1.154 | — / 9.92 |

## [v2] `lag_gbdt` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.284** | Mean Station MAE: **6.310** | Median Station RMSE: **7.078**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.06 | **3.169** | 4.111 | 0.7900 | 1.621 | 3.20 / 3.14 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.40 | **3.410** | 4.565 | 0.7416 | 0.883 | 3.43 / 3.39 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.30 | **3.445** | 4.744 | 0.7936 | 1.559 | 3.39 / 3.51 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.18 | **3.488** | 4.811 | 0.7101 | -0.183 | 3.47 / 3.51 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.71 | **3.533** | 5.110 | 0.6112 | 1.573 | 3.49 / 3.57 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.01 | **3.557** | 4.763 | 0.7066 | 0.063 | 3.50 / 3.62 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 23.08 | **3.596** | 4.816 | 0.7838 | 0.620 | 3.54 / 3.66 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.59 | **3.700** | 4.843 | 0.5730 | 2.093 | 3.72 / 3.68 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.84 | **3.734** | 4.759 | 0.7426 | 1.523 | 3.72 / 3.75 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.42 | **3.776** | 4.866 | 0.7651 | 0.854 | 3.68 / 3.88 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.65 | **3.780** | 4.941 | 0.6735 | 2.033 | 3.64 / 3.92 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 20.10 | **3.916** | 5.025 | 0.7259 | 1.899 | 3.81 / 4.02 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.46 | **3.919** | 5.434 | 0.7307 | 0.801 | 3.81 / 4.03 |
| `OPENAQ_5545` | Chulalongkorn Hospital | ภาคกลางและตะวันตก | 937 | 22.72 | 24.49 | **3.922** | 5.015 | 0.7463 | 1.772 | 3.85 / 3.99 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.73 | **3.933** | 5.028 | 0.7396 | 1.149 | 3.89 / 3.97 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 50.09 | **36.060** | 66.175 | 0.4550 | -27.260 | 35.40 / 36.72 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 38.58 | **22.608** | 51.801 | 0.4672 | -12.914 | 22.55 / 22.67 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 33.56 | **22.594** | 43.348 | 0.4288 | -13.511 | 22.22 / 22.98 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 35.88 | **19.215** | 37.473 | 0.5550 | -15.296 | 19.18 / 19.25 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 42.20 | **17.792** | 29.581 | 0.5687 | -9.383 | 17.42 / 18.18 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.37 | **12.652** | 21.247 | 0.7041 | 0.759 | 12.51 / 12.80 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.92 | **12.084** | 20.734 | 0.5273 | -6.721 | 12.09 / 12.08 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.25 | **11.869** | 24.091 | 0.5893 | -4.011 | 11.47 / 12.28 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 32.98 | **11.588** | 15.266 | 0.6122 | 3.405 | 11.32 / 11.87 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 27.63 | **11.485** | 15.965 | 0.4782 | 4.972 | 11.47 / 11.49 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.20 | **11.281** | 18.718 | 0.6918 | 5.135 | 11.18 / 11.38 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 26.73 | **11.060** | 17.277 | 0.6433 | -3.303 | 11.07 / 11.05 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.59 | **10.719** | 11.732 | -1.6077 | 9.845 | 10.31 / 11.15 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.62 | **10.507** | 12.286 | 0.0663 | 9.346 | 10.36 / 10.66 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 29.21 | **10.155** | 24.676 | 0.6702 | -8.411 | 10.17 / 10.14 |

## [v2] `ssm_gru_vsn` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.318** | Mean Station MAE: **6.232** | Median Station RMSE: **6.903**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.12 | **3.513** | 4.945 | 0.6996 | 0.680 | 3.51 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.20 | **3.798** | 5.434 | 0.5015 | 0.556 | 3.80 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.45 | **3.842** | 5.220 | 0.6492 | -0.549 | 3.84 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.66 | **3.851** | 4.995 | 0.6612 | 1.565 | 3.85 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.47 | **3.865** | 5.156 | 0.7095 | 0.066 | 3.87 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.47 | **3.915** | 5.526 | 0.7270 | 1.621 | 3.92 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 20.11 | **3.919** | 5.109 | 0.6500 | 2.360 | 3.92 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.46 | **3.922** | 5.227 | 0.7315 | 0.774 | 3.92 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.20 | **3.960** | 5.092 | 0.7246 | 0.982 | 3.96 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 20.14 | **4.019** | 5.341 | 0.7110 | 0.452 | 4.02 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.79 | **4.047** | 5.625 | 0.7119 | 0.173 | 4.05 / — |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 430 | 19.09 | 18.07 | **4.052** | 5.811 | 0.8143 | -1.019 | 4.05 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.92 | **4.054** | 5.427 | 0.7225 | 0.210 | 4.05 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.15 | **4.072** | 5.635 | 0.7132 | 0.553 | 4.07 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 20.20 | **4.105** | 5.481 | 0.6907 | 0.612 | 4.11 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 62.74 | **31.655** | 55.339 | 0.6193 | -14.495 | 31.66 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 35.49 | **19.772** | 38.963 | 0.5320 | -10.784 | 19.77 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 42.38 | **19.378** | 44.242 | 0.6124 | -9.431 | 19.38 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 41.86 | **17.083** | 28.663 | 0.5919 | -9.207 | 17.08 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.17 | **16.361** | 31.048 | 0.6945 | -11.062 | 16.36 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 44.22 | **13.919** | 21.861 | 0.6879 | 6.477 | 13.92 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 31.59 | **13.007** | 22.636 | 0.5456 | 9.801 | 13.01 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 26.17 | **12.806** | 21.721 | 0.4823 | -8.572 | 12.81 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 23.54 | **12.670** | 13.927 | -8.8324 | 12.328 | 12.67 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 25.88 | **10.939** | 15.630 | 0.4978 | 3.244 | 10.94 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.36 | **10.867** | 12.883 | -0.0272 | 10.050 | 10.87 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 22.42 | **10.216** | 21.907 | 0.6464 | -5.294 | 10.22 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.47 | **9.391** | 13.300 | 0.7552 | 4.006 | 9.39 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 33.26 | **9.388** | 13.840 | 0.6766 | 3.954 | 9.39 / — |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 462 | 29.86 | 27.92 | **9.321** | 14.491 | 0.7476 | -1.933 | 9.32 / — |

## [v2] `ssm_gru_vsn` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.390** | Mean Station MAE: **6.263** | Median Station RMSE: **6.972**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.57 | **3.618** | 4.674 | 0.6918 | 1.355 | 3.85 / 3.35 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.14 | **3.686** | 5.160 | 0.7558 | 1.404 | 3.92 / 3.44 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.32 | **3.719** | 5.213 | 0.5053 | 0.819 | 3.80 / 3.64 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.42 | **3.802** | 5.140 | 0.6582 | -0.527 | 3.84 / 3.76 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.30 | **3.834** | 4.912 | 0.7459 | 1.121 | 3.96 / 3.71 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.61 | **3.838** | 5.000 | 0.7158 | 0.287 | 3.87 / 3.81 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.71 | **3.881** | 5.011 | 0.6642 | 2.096 | 3.92 / 3.84 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.91 | **3.915** | 5.408 | 0.7333 | 0.259 | 4.05 / 3.78 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.85 | **3.935** | 5.232 | 0.7448 | 0.383 | 4.05 / 3.81 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.66 | **3.989** | 5.198 | 0.7319 | 1.095 | 3.92 / 4.06 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.74 | **3.999** | 5.302 | 0.6515 | 2.224 | 4.12 / 3.88 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.08 | **4.007** | 5.469 | 0.7266 | 0.547 | 4.07 / 3.94 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 20.52 | **4.009** | 5.338 | 0.7094 | 0.911 | 4.02 / 4.00 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.60 | **4.079** | 5.473 | 0.7329 | -0.091 | 4.13 / 4.03 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 22.68 | **4.091** | 5.579 | 0.7885 | -1.019 | 4.22 / 3.96 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 61.63 | **33.535** | 58.240 | 0.5779 | -15.719 | 31.66 / 35.41 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.16 | **20.506** | 47.355 | 0.5548 | -10.333 | 19.38 / 21.66 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.44 | **19.200** | 37.956 | 0.5621 | -10.633 | 19.77 / 18.62 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.05 | **16.985** | 28.521 | 0.5991 | -8.529 | 17.08 / 16.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.08 | **16.414** | 30.560 | 0.7041 | -9.105 | 16.36 / 16.47 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.52 | **14.399** | 22.878 | 0.6569 | 4.917 | 13.92 / 14.89 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.40 | **12.708** | 21.679 | 0.5866 | 9.339 | 13.01 / 12.40 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.68 | **12.613** | 21.130 | 0.5090 | -7.960 | 12.81 / 12.42 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 23.02 | **12.019** | 13.376 | -7.9914 | 11.672 | 12.67 / 11.36 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.93 | **11.025** | 15.860 | 0.4850 | 3.268 | 10.94 / 11.11 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 23.16 | **10.449** | 21.808 | 0.6634 | -5.102 | 10.22 / 10.69 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.16 | **10.448** | 11.823 | -1.6485 | 9.417 | 9.43 / 11.52 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.66 | **10.324** | 12.320 | 0.0611 | 9.385 | 10.87 / 9.77 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.84 | **9.936** | 12.753 | -0.4958 | -9.454 | 11.48 / 8.39 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 40.43 | **9.680** | 13.557 | 0.7437 | 3.995 | 9.39 / 9.97 |

## [v2] `ssm_gru_vsn` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.233** | Mean Station MAE: **6.244** | Median Station RMSE: **6.801**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 17.46 | **3.348** | 4.271 | 0.7303 | 1.111 | — / 3.35 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 21.79 | **3.445** | 4.745 | 0.7876 | 1.175 | — / 3.44 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.45 | **3.638** | 4.975 | 0.5096 | 1.091 | — / 3.64 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.41 | **3.706** | 4.721 | 0.7673 | 1.263 | — / 3.71 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.39 | **3.760** | 5.058 | 0.6674 | -0.504 | — / 3.76 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.04 | **3.782** | 5.180 | 0.7549 | 0.345 | — / 3.78 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.75 | **3.812** | 4.837 | 0.7227 | 0.510 | — / 3.81 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.77 | **3.814** | 5.025 | 0.7669 | 0.559 | — / 3.81 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.31 | **3.844** | 4.909 | 0.6784 | 1.828 | — / 3.84 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.72 | **3.876** | 5.031 | 0.6726 | 2.266 | — / 3.88 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.02 | **3.941** | 5.294 | 0.7405 | 0.540 | — / 3.94 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.42 | **3.957** | 5.364 | -0.3330 | 2.954 | — / 3.96 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.29 | **3.960** | 5.314 | 0.5786 | 2.195 | — / 3.96 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 24.01 | **3.964** | 5.269 | 0.6453 | -0.264 | — / 3.96 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 22.78 | **3.964** | 5.402 | 0.8025 | -0.948 | — / 3.96 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 60.52 | **35.415** | 61.002 | 0.5363 | -16.943 | — / 35.41 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 39.91 | **21.658** | 50.336 | 0.4956 | -11.254 | — / 21.66 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.41 | **18.618** | 36.902 | 0.5917 | -10.480 | — / 18.62 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.30 | **16.883** | 28.373 | 0.6063 | -7.823 | — / 16.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 44.00 | **16.467** | 30.060 | 0.7137 | -7.134 | — / 16.47 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.80 | **14.886** | 23.866 | 0.6252 | 3.334 | — / 14.89 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.18 | **12.422** | 20.527 | 0.5356 | -7.354 | — / 12.42 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 31.21 | **12.402** | 20.656 | 0.6277 | 8.868 | — / 12.40 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 22.49 | **11.363** | 12.797 | -7.1742 | 11.012 | — / 11.36 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 25.98 | **11.113** | 16.093 | 0.4720 | 3.292 | — / 11.11 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 23.91 | **10.688** | 21.706 | 0.6794 | -4.905 | — / 10.69 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 39.08 | **10.515** | 13.004 | -0.9295 | 9.283 | — / 10.52 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 24.06 | **10.163** | 41.236 | 0.0010 | -0.491 | — / 10.16 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 40.39 | **9.975** | 13.814 | 0.7317 | 3.984 | — / 9.97 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 27.94 | **9.773** | 11.720 | 0.1506 | 8.711 | — / 9.77 |

## [v2] `ssm_gru_vsn` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.483** | Mean Station MAE: **6.434** | Median Station RMSE: **7.119**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 14.92 | **3.221** | 4.263 | 0.1753 | 0.465 | 3.19 / 3.25 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 15.96 | **3.367** | 4.542 | 0.7436 | 0.520 | 3.35 / 3.38 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.63 | **3.668** | 4.948 | 0.5544 | 0.127 | 3.69 / 3.64 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.25 | **3.852** | 4.931 | 0.6748 | 1.631 | 3.82 / 3.88 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.36 | **4.034** | 5.597 | 0.8178 | -1.113 | 4.07 / 3.99 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.74 | **4.044** | 5.127 | 0.6292 | 1.521 | 4.05 / 4.04 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.73 | **4.049** | 5.427 | 0.7299 | 1.990 | 4.03 / 4.07 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.63 | **4.121** | 5.481 | 0.5526 | 1.490 | 4.15 / 4.09 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.96 | **4.141** | 5.441 | 0.6951 | 1.377 | 4.16 / 4.12 |
| `OPENAQ_368405` | Bang Khae Phirom Park | ภาคกลางและตะวันตก | 936 | 16.45 | 18.85 | **4.183** | 5.508 | 0.5966 | 2.405 | 4.17 / 4.20 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.93 | **4.205** | 5.684 | 0.8464 | 1.331 | 4.22 / 4.19 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.96 | **4.209** | 5.657 | 0.5860 | -0.990 | 4.20 / 4.22 |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 342 | 22.02 | 23.19 | **4.218** | 5.625 | 0.6875 | 1.169 | 4.11 / 5.24 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.47 | **4.222** | 5.495 | 0.7004 | 0.905 | 4.22 / 4.22 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.64 | **4.227** | 5.362 | 0.6973 | 1.462 | 4.23 / 4.22 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.34 | **36.094** | 64.060 | 0.4893 | -23.011 | 35.85 / 36.34 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.69 | **22.540** | 48.681 | 0.5295 | -6.798 | 22.32 / 22.76 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.77 | **19.039** | 37.145 | 0.5806 | -9.302 | 18.72 / 19.36 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 40.74 | **17.687** | 30.377 | 0.5452 | -10.838 | 17.47 / 17.91 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 39.15 | **16.984** | 32.270 | 0.6700 | -12.027 | 17.02 / 16.94 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 44.46 | **14.065** | 21.433 | 0.6989 | 6.854 | 13.83 / 14.30 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.16 | **12.917** | 22.168 | 0.5677 | 9.104 | 12.73 / 13.11 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.75 | **12.760** | 21.078 | 0.5114 | -5.889 | 12.78 / 12.74 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 23.20 | **12.054** | 12.721 | -7.1325 | 11.855 | 12.18 / 11.93 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.96 | **11.620** | 13.449 | -0.1188 | 10.687 | 11.72 / 11.51 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.29 | **11.349** | 15.834 | 0.5829 | 7.707 | 11.36 / 11.34 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 24.74 | **10.945** | 22.221 | 0.6506 | -3.516 | 10.70 / 11.19 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.61 | **10.614** | 14.871 | 0.5472 | 3.946 | 10.64 / 10.58 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.81 | **9.928** | 12.565 | -0.4519 | -9.479 | 10.24 / 9.61 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 31.25 | **9.435** | 22.283 | 0.7311 | -6.376 | 9.50 / 9.37 |

## [v2] `st_sat_gnn` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.225** | Mean Station MAE: **6.083** | Median Station RMSE: **6.819**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.46 | **2.616** | 3.301 | 0.5154 | 1.015 | 2.62 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.85 | **3.282** | 4.366 | 0.7659 | 0.409 | 3.28 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 14.04 | **3.685** | 4.710 | 0.0903 | 2.015 | 3.69 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.95 | **3.720** | 4.932 | 0.6697 | 1.855 | 3.72 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.21 | **3.965** | 5.328 | 0.6613 | 1.638 | 3.96 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.46 | **3.981** | 5.765 | 0.5293 | -0.113 | 3.98 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 19.86 | **3.985** | 4.964 | 0.6695 | 2.115 | 3.98 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.87 | **4.010** | 5.316 | 0.5228 | 2.228 | 4.01 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 20.64 | **4.016** | 5.446 | 0.6947 | 1.052 | 4.02 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.83 | **4.032** | 5.297 | 0.7242 | 1.146 | 4.03 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.25 | **4.040** | 5.366 | 0.6294 | -0.756 | 4.04 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.93 | **4.043** | 5.229 | 0.7013 | 0.518 | 4.04 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 22.50 | **4.043** | 5.349 | 0.7305 | -0.212 | 4.04 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 23.34 | **4.090** | 5.609 | 0.7146 | -0.228 | 4.09 / — |
| `OPENAQ_225673` | National Housing Authority Dindaeng | ภาคกลางและตะวันตก | 327 | 25.20 | 25.39 | **4.091** | 5.629 | 0.7368 | 0.194 | 4.09 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 68.70 | **27.829** | 47.036 | 0.7250 | -8.530 | 27.83 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 46.95 | **18.932** | 41.113 | 0.6653 | -4.864 | 18.93 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 41.70 | **17.927** | 32.701 | 0.6703 | -4.574 | 17.93 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 36.62 | **16.130** | 29.470 | 0.2299 | 14.831 | 16.13 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 49.49 | **15.726** | 23.557 | 0.6376 | 11.745 | 15.73 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 48.09 | **14.720** | 23.035 | 0.7365 | -2.971 | 14.72 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 48.02 | **12.923** | 22.239 | 0.8433 | -3.212 | 12.92 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.79 | **12.270** | 21.021 | 0.5151 | -8.959 | 12.27 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.65 | **11.256** | 13.416 | -0.1138 | 10.331 | 11.26 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 44.96 | **11.255** | 15.376 | 0.6729 | 8.502 | 11.26 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 25.46 | **9.975** | 14.755 | 0.5524 | 2.828 | 9.97 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 35.05 | **9.718** | 14.385 | 0.6506 | 5.738 | 9.72 / — |
| `OPENAQ_6165738` | Wat Thong Song Tham Child Development Center | ภาคกลางและตะวันตก | 253 | 36.73 | 29.51 | **9.424** | 12.093 | 0.1491 | -7.220 | 9.42 / — |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 469 | 22.74 | 30.20 | **9.248** | 15.581 | 0.4120 | 7.460 | 9.25 / — |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 464 | 22.41 | 25.14 | **9.193** | 29.890 | 0.0515 | 2.737 | 9.19 / — |

## [v2] `st_sat_gnn` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.293** | Mean Station MAE: **6.176** | Median Station RMSE: **6.914**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.49 | **2.644** | 3.346 | 0.4918 | 1.031 | 2.62 / 2.67 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.03 | **3.305** | 4.387 | 0.7608 | 0.593 | 3.28 / 3.33 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 14.20 | **3.771** | 4.865 | 0.0967 | 1.976 | 3.69 / 5.45 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.15 | **3.775** | 5.072 | 0.5318 | 1.645 | 4.01 / 3.53 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.13 | **3.877** | 5.172 | 0.6683 | 1.614 | 3.96 / 3.78 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 20.40 | **4.036** | 5.456 | 0.6935 | 0.815 | 4.02 / 4.06 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.72 | **4.056** | 5.300 | 0.7213 | 1.155 | 4.03 / 4.08 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.54 | **4.072** | 5.207 | 0.6174 | 2.324 | 3.72 / 4.48 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.98 | **4.089** | 5.327 | 0.7355 | 0.511 | 4.04 / 4.14 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 23.51 | **4.131** | 5.584 | 0.7219 | -0.181 | 4.09 / 4.17 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.20 | **4.133** | 5.289 | 0.6820 | 0.881 | 4.04 / 4.22 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.90 | **4.159** | 5.223 | 0.7127 | 1.722 | 4.12 / 4.20 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 20.01 | **4.172** | 5.153 | 0.6449 | 2.393 | 3.98 / 4.36 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.86 | **4.176** | 5.934 | 0.4971 | -0.780 | 3.98 / 4.38 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.42 | **4.179** | 5.625 | 0.7114 | 0.767 | 4.13 / 4.23 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 61.26 | **31.276** | 55.591 | 0.6154 | -16.085 | 27.83 / 34.72 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.27 | **19.812** | 44.279 | 0.6107 | -7.221 | 18.93 / 20.71 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 40.01 | **19.425** | 35.713 | 0.6123 | -7.062 | 17.93 / 20.95 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.27 | **15.793** | 25.964 | 0.6677 | -6.311 | 14.72 / 16.91 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 44.49 | **14.526** | 26.610 | 0.7756 | -6.687 | 12.92 / 16.14 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 44.82 | **14.306** | 21.760 | 0.6896 | 7.218 | 15.73 / 12.87 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.80 | **13.756** | 25.127 | 0.4446 | 11.734 | 16.13 / 11.33 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.56 | **12.122** | 20.749 | 0.5266 | -8.076 | 12.27 / 11.97 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.11 | **11.739** | 13.778 | -0.1742 | 10.837 | 11.26 / 12.23 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.38 | **10.595** | 14.452 | 0.7087 | 6.947 | 11.26 / 9.92 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.37 | **10.353** | 12.875 | -0.5243 | -9.924 | 11.28 / 9.43 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 25.48 | **9.820** | 14.323 | 0.5800 | 2.816 | 9.97 / 9.66 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 32.90 | **9.469** | 14.145 | 0.6671 | 3.324 | 9.72 / 9.21 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.36 | **9.401** | 18.472 | 0.7585 | -2.894 | 8.84 / 9.98 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 33.66 | **9.369** | 10.858 | -1.2339 | 7.918 | 11.19 / 7.46 |

## [v2] `st_sat_gnn` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.367** | Mean Station MAE: **6.292** | Median Station RMSE: **7.070**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 15.51 | **2.671** | 3.391 | 0.4673 | 1.047 | — / 2.67 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.21 | **3.327** | 4.409 | 0.7555 | 0.781 | — / 3.33 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.40 | **3.532** | 4.807 | 0.5422 | 1.044 | — / 3.53 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.04 | **3.784** | 5.003 | 0.6762 | 1.588 | — / 3.78 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 20.16 | **4.056** | 5.466 | 0.6922 | 0.573 | — / 4.06 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 23.60 | **4.080** | 5.304 | 0.7182 | 1.164 | — / 4.08 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 23.46 | **4.137** | 5.305 | 0.7402 | 1.249 | — / 4.14 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.68 | **4.174** | 5.558 | 0.7293 | -0.132 | — / 4.17 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.07 | **4.199** | 5.281 | 0.7088 | 1.917 | — / 4.20 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.79 | **4.211** | 5.532 | 0.7168 | 1.307 | — / 4.21 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.49 | **4.224** | 5.350 | 0.6608 | 1.248 | — / 4.22 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.60 | **4.231** | 5.574 | 0.7162 | 0.907 | — / 4.23 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 24.22 | **4.323** | 5.903 | 0.7183 | 0.120 | — / 4.32 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 22.81 | **4.338** | 5.809 | 0.7716 | -0.919 | — / 4.34 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 24.33 | **4.357** | 5.473 | 0.7919 | 0.189 | — / 4.36 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 53.82 | **34.722** | 62.994 | 0.5056 | -23.639 | — / 34.72 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 38.29 | **20.951** | 38.541 | 0.5546 | -9.596 | — / 20.95 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 41.53 | **20.711** | 47.292 | 0.5547 | -9.629 | — / 20.71 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 42.33 | **16.909** | 28.698 | 0.5972 | -9.789 | — / 16.91 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 40.95 | **16.140** | 30.383 | 0.7075 | -10.186 | — / 16.14 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.09 | **12.867** | 19.772 | 0.7427 | 2.628 | — / 12.87 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.57 | **12.229** | 14.135 | -0.2354 | 11.351 | — / 12.23 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.33 | **11.975** | 20.474 | 0.5380 | -7.200 | — / 11.97 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.91 | **11.330** | 19.727 | 0.6604 | 8.571 | — / 11.33 |
| `OPENAQ_225609` | Nakhonsawan Irrigation Project | ภาคกลางและตะวันตก | 132 | 34.16 | 29.55 | **10.120** | 14.306 | 0.3340 | -4.601 | — / 10.12 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 25.45 | **9.976** | 19.186 | 0.7495 | -3.358 | — / 9.98 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 41.77 | **9.921** | 13.443 | 0.7459 | 5.359 | — / 9.92 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 25.49 | **9.660** | 13.864 | 0.6081 | 2.803 | — / 9.66 |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 477 | 27.10 | 20.03 | **9.544** | 14.602 | 0.4065 | -7.071 | — / 9.54 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 48.46 | **9.515** | 15.103 | 0.7576 | 5.910 | — / 9.52 |

## [v2] `st_sat_gnn` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.252** | Mean Station MAE: **6.193** | Median Station RMSE: **7.050**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 13.72 | **3.546** | 4.700 | 0.1567 | 1.498 | 3.48 / 4.80 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 19.01 | **3.609** | 4.727 | 0.7011 | 1.393 | 3.52 / 3.70 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.51 | **3.660** | 4.777 | -0.0355 | 2.052 | 3.80 / 3.52 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.55 | **3.779** | 4.864 | 0.7060 | 2.111 | 3.76 / 3.79 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.33 | **3.873** | 4.966 | 0.6520 | 2.111 | 3.76 / 4.00 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.35 | **3.922** | 5.275 | 0.7240 | 0.785 | 3.88 / 3.96 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.54 | **3.960** | 5.158 | 0.7199 | 1.353 | 3.94 / 3.98 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 16.60 | **3.963** | 5.330 | 0.4468 | 1.647 | 3.87 / 4.07 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.98 | **3.980** | 5.128 | 0.7011 | 0.657 | 4.02 / 3.94 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.10 | **3.988** | 5.390 | 0.6242 | -0.852 | 3.92 / 4.06 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.31 | **4.041** | 5.626 | 0.7114 | -0.351 | 4.00 / 4.08 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 22.62 | **4.042** | 5.735 | 0.7765 | -1.087 | 4.03 / 4.05 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 24.40 | **4.086** | 5.879 | 0.7990 | -2.073 | 4.04 / 4.13 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 18.20 | **4.096** | 5.946 | 0.8044 | -0.907 | 4.04 / 4.16 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 927 | 23.69 | 24.22 | **4.100** | 5.591 | 0.7212 | 0.536 | 4.07 / 4.14 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.41 | **32.396** | 58.328 | 0.5766 | -20.932 | 31.56 / 33.24 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 42.66 | **20.184** | 45.651 | 0.5862 | -8.837 | 20.08 / 20.29 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 42.13 | **20.175** | 35.322 | 0.6207 | -4.937 | 19.51 / 20.85 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 45.80 | **15.218** | 24.836 | 0.6960 | -5.779 | 14.68 / 15.78 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 43.22 | **13.098** | 21.011 | 0.7106 | 5.617 | 12.95 / 13.24 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 44.88 | **12.888** | 23.060 | 0.8315 | -6.304 | 12.65 / 13.12 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.16 | **12.771** | 22.826 | 0.5416 | 10.102 | 12.88 / 12.66 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 27.36 | **11.913** | 19.826 | 0.5678 | -7.273 | 11.96 / 11.87 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.57 | **11.337** | 13.792 | -0.1766 | 10.305 | 11.21 / 11.46 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.22 | **10.819** | 15.393 | 0.5149 | 3.565 | 10.93 / 10.70 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.44 | **10.771** | 11.841 | -1.6565 | 9.701 | 10.55 / 11.01 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 33.03 | **10.569** | 14.171 | 0.6659 | 3.456 | 10.48 / 10.66 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.21 | **10.338** | 13.112 | -0.5811 | -10.081 | 10.96 / 9.71 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 41.78 | **10.281** | 14.016 | 0.7260 | 5.342 | 10.26 / 10.31 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.00 | **9.652** | 19.081 | 0.7423 | -3.260 | 9.19 / 10.13 |

## [v2] `vsn_tcn_patch` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.174** | Mean Station MAE: **5.992** | Median Station RMSE: **6.783**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 14.60 | **2.655** | 3.509 | 0.4524 | 0.151 | 2.65 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.53 | **3.237** | 4.233 | 0.7799 | 0.090 | 3.24 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 13.70 | **3.590** | 4.245 | 0.6132 | 3.196 | 3.59 / — |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 457 | 20.85 | 22.30 | **3.623** | 5.096 | 0.7678 | 1.447 | 3.62 / — |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 487 | 17.75 | 18.77 | **3.711** | 4.562 | 0.7210 | 1.016 | 3.71 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.62 | **3.778** | 4.666 | 0.7043 | 1.516 | 3.78 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 13.69 | **3.821** | 4.800 | 0.0554 | 1.662 | 3.82 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.89 | **3.898** | 5.179 | 0.6799 | 1.317 | 3.90 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 18.79 | **3.925** | 5.677 | 0.7065 | -0.836 | 3.92 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 17.33 | **3.929** | 4.845 | 0.5527 | 2.520 | 3.93 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.65 | **3.969** | 5.177 | 0.7072 | 0.246 | 3.97 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 18.54 | **3.978** | 5.009 | 0.7335 | 0.328 | 3.98 / — |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 470 | 22.71 | 21.43 | **3.985** | 5.455 | 0.7196 | -1.283 | 3.98 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 22.69 | **4.004** | 5.658 | 0.7108 | 0.101 | 4.00 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 22.31 | **4.007** | 5.272 | 0.7268 | -0.378 | 4.01 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 61.14 | **29.967** | 53.913 | 0.6387 | -16.100 | 29.97 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 45.88 | **19.123** | 42.190 | 0.6475 | -5.935 | 19.12 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 38.17 | **17.712** | 34.643 | 0.6300 | -8.104 | 17.71 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 49.21 | **15.186** | 21.692 | 0.6927 | 11.466 | 15.19 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 34.21 | **15.043** | 25.871 | 0.4065 | 12.425 | 15.04 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 43.81 | **14.612** | 23.960 | 0.7149 | -7.254 | 14.61 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 42.60 | **14.502** | 27.563 | 0.7592 | -8.633 | 14.50 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 25.89 | **12.690** | 22.153 | 0.4615 | -8.857 | 12.69 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.52 | **12.195** | 14.906 | -0.3751 | 11.207 | 12.20 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 23.70 | **10.482** | 15.818 | 0.4856 | 1.070 | 10.48 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.17 | **10.264** | 10.974 | -5.1052 | 9.962 | 10.26 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 26.45 | **9.532** | 17.806 | 0.7664 | -1.264 | 9.53 / — |
| `OPENAQ_701` | Sukhothai Thammathirat Open University | ภาคกลางและตะวันตก | 461 | 25.38 | 22.18 | **9.204** | 12.769 | 0.6075 | -3.202 | 9.20 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 40.91 | **9.182** | 12.850 | 0.7715 | 4.447 | 9.18 / — |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 486 | 27.17 | 20.80 | **9.069** | 13.521 | 0.4888 | -6.369 | 9.07 / — |

## [v2] `vsn_tcn_patch` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.362** | Mean Station MAE: **6.285** | Median Station RMSE: **6.859**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.03 | **3.359** | 4.411 | 0.7582 | 0.593 | 3.24 / 3.48 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.29 | **3.737** | 5.116 | 0.7600 | 1.550 | 3.62 / 3.86 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.98 | **3.849** | 4.753 | 0.6979 | 1.362 | 3.71 / 3.99 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 13.88 | **3.911** | 4.918 | 0.0769 | 1.649 | 3.82 / 5.69 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 14.07 | **3.926** | 4.726 | 0.5407 | 3.561 | 3.59 / 4.30 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 22.57 | **4.021** | 5.287 | 0.7227 | 0.004 | 4.01 / 4.04 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.61 | **4.037** | 5.131 | 0.7007 | 0.285 | 3.97 / 4.11 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 15.83 | **4.060** | 5.739 | 0.5297 | -1.808 | 4.08 / 4.04 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.04 | **4.063** | 5.387 | 0.7295 | -0.424 | 3.98 / 4.14 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.27 | **4.075** | 5.625 | 0.7114 | -0.392 | 3.92 / 4.23 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 19.96 | **4.093** | 5.251 | 0.7187 | 0.350 | 4.01 / 4.18 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.04 | **4.112** | 5.075 | 0.7288 | 0.860 | 3.98 / 4.25 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.97 | **4.114** | 5.461 | 0.6142 | -0.981 | 4.06 / 4.17 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.35 | **4.119** | 4.982 | 0.6498 | 2.132 | 3.78 / 4.51 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.59 | **4.121** | 5.472 | 0.7551 | -1.767 | 4.07 / 4.17 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 59.93 | **33.326** | 58.615 | 0.5724 | -17.420 | 29.97 / 36.69 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 45.07 | **19.786** | 44.188 | 0.6123 | -6.424 | 19.12 / 20.46 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.58 | **18.333** | 35.948 | 0.6072 | -9.488 | 17.71 / 18.97 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 50.71 | **17.054** | 24.136 | 0.6181 | 13.103 | 15.19 / 18.95 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.95 | **15.966** | 26.320 | 0.6586 | -7.636 | 14.61 / 17.38 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 35.27 | **15.589** | 25.998 | 0.4054 | 13.212 | 15.04 / 16.15 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.87 | **15.148** | 28.381 | 0.7448 | -8.313 | 14.50 / 15.80 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 31.05 | **12.617** | 15.254 | -0.4394 | 11.784 | 12.20 / 13.04 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 26.80 | **12.533** | 21.609 | 0.4865 | -7.832 | 12.69 / 12.38 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 37.41 | **12.182** | 14.050 | -2.7402 | 11.676 | 15.89 / 8.29 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 22.44 | **11.340** | 12.302 | -6.6061 | 11.092 | 10.26 / 12.42 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 24.59 | **10.465** | 15.470 | 0.5100 | 1.928 | 10.48 / 10.45 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 26.48 | **10.464** | 19.809 | 0.7223 | -1.775 | 9.53 / 11.42 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.51 | **9.332** | 11.969 | -0.3174 | -8.776 | 10.87 / 7.79 |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 963 | 27.14 | 20.59 | **9.206** | 13.687 | 0.4773 | -6.551 | 9.07 / 9.35 |

## [v2] `vsn_tcn_patch` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.459** | Mean Station MAE: **6.584** | Median Station RMSE: **7.035**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.54 | **3.483** | 4.586 | 0.7355 | 1.107 | — / 3.48 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 434 | 20.61 | 22.27 | **3.858** | 5.136 | 0.7512 | 1.658 | — / 3.86 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 480 | 17.48 | 19.20 | **3.990** | 4.939 | 0.6745 | 1.712 | — / 3.99 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 22.83 | **4.036** | 5.302 | 0.7184 | 0.390 | — / 4.04 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.07 | **4.044** | 5.805 | 0.5144 | -1.636 | — / 4.04 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.56 | **4.107** | 5.085 | 0.6936 | 0.324 | — / 4.11 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.66 | **4.142** | 5.316 | 0.7391 | 0.453 | — / 4.14 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.49 | **4.171** | 5.406 | 0.6200 | -0.403 | — / 4.17 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.57 | **4.172** | 5.491 | 0.7542 | -1.806 | — / 4.17 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 471 | 19.53 | 20.32 | **4.179** | 5.279 | 0.7137 | 0.784 | — / 4.18 |
| `OPENAQ_368405` | Bang Khae Phirom Park | ภาคกลางและตะวันตก | 462 | 16.35 | 18.69 | **4.179** | 5.480 | 0.6085 | 2.345 | — / 4.18 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 19.75 | **4.227** | 5.572 | 0.7163 | 0.055 | — / 4.23 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.55 | **4.249** | 5.141 | 0.7240 | 1.402 | — / 4.25 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 14.49 | **4.298** | 5.206 | 0.4673 | 3.965 | — / 4.30 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 23.13 | **4.389** | 5.977 | 0.7113 | -0.976 | — / 4.39 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 58.72 | **36.685** | 62.967 | 0.5060 | -18.740 | — / 36.69 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 44.24 | **20.463** | 46.140 | 0.5761 | -6.923 | — / 20.46 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 36.99 | **18.966** | 37.231 | 0.5844 | -10.898 | — / 18.97 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 52.23 | **18.949** | 26.383 | 0.5420 | 14.763 | — / 18.95 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 44.09 | **17.377** | 28.571 | 0.6008 | -8.033 | — / 17.38 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 36.35 | **16.147** | 26.127 | 0.4043 | 14.015 | — / 16.15 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 43.14 | **15.798** | 29.181 | 0.7302 | -7.992 | — / 15.80 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 31.59 | **13.045** | 15.599 | -0.5046 | 12.370 | — / 13.04 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 479 | 11.48 | 23.71 | **12.423** | 13.507 | -8.1069 | 12.229 | — / 12.42 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.71 | **12.378** | 21.055 | 0.5114 | -6.817 | — / 12.38 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 26.52 | **11.418** | 21.667 | 0.6805 | -2.297 | — / 11.42 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 25.49 | **10.448** | 15.104 | 0.5350 | 2.809 | — / 10.45 |
| `OPENAQ_225609` | Nakhonsawan Irrigation Project | ภาคกลางและตะวันตก | 132 | 34.16 | 33.01 | **9.886** | 12.948 | 0.4544 | -1.151 | — / 9.89 |
| `OPENAQ_1290682` | Ranong Municipal office | ภาคใต้ | 210 | 15.83 | 22.97 | **9.463** | 10.720 | -1.9306 | 7.136 | — / 9.46 |
| `OPENAQ_225584` | Samut Songkhram Health Office | ภาคกลางและตะวันตก | 477 | 27.10 | 20.37 | **9.345** | 13.854 | 0.4657 | -6.736 | — / 9.35 |

## [v2] `vsn_tcn_patch` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.346** | Mean Station MAE: **6.264** | Median Station RMSE: **7.056**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.48 | **3.317** | 4.393 | 0.7602 | 1.047 | 3.35 / 3.28 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 21.63 | **3.531** | 4.787 | 0.7898 | 0.893 | 3.54 / 3.52 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.21 | **3.622** | 5.025 | 0.5405 | 0.705 | 3.69 / 3.56 |
| `OPENAQ_225650` | The Government Public Relations Department | ภาคกลางและตะวันตก | 967 | 17.62 | 18.70 | **3.639** | 4.482 | 0.7313 | 1.081 | 3.57 / 3.71 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 17.83 | **3.698** | 4.498 | 0.7145 | 1.615 | 3.69 / 3.71 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.21 | **3.930** | 4.966 | 0.7196 | 0.890 | 3.98 / 3.88 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 16.82 | **3.946** | 5.296 | 0.6372 | -1.128 | 3.90 / 3.99 |
| `OPENAQ_228542` | Nong Prajak Public Park, Udon Thani | ภาคตะวันออกเฉียงเหนือ | 956 | 21.60 | 22.86 | **3.952** | 5.943 | 0.8321 | 1.265 | 3.97 / 3.94 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.40 | **4.004** | 5.276 | 0.7405 | -0.064 | 4.01 / 4.00 |
| `OPENAQ_228544` | Meteorological stations, Sakon Nakhon | ภาคตะวันออกเฉียงเหนือ | 954 | 18.57 | 19.16 | **4.017** | 5.713 | 0.8417 | 0.589 | 4.02 / 4.01 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.95 | **4.031** | 5.314 | 0.5794 | 1.808 | 4.02 / 4.04 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 22.97 | **4.055** | 5.221 | 0.7295 | 0.407 | 4.00 / 4.11 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 15.81 | **4.060** | 5.815 | 0.5170 | -1.827 | 4.07 / 4.05 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 19.28 | **4.064** | 5.604 | 0.7136 | -0.374 | 4.08 / 4.05 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 20.50 | **4.083** | 5.267 | 0.7170 | 0.889 | 4.07 / 4.10 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 49.42 | **34.810** | 64.926 | 0.4754 | -27.929 | 34.49 / 35.13 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 39.79 | **20.331** | 48.884 | 0.5255 | -11.704 | 20.34 / 20.32 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 36.24 | **16.779** | 34.278 | 0.6428 | -10.829 | 16.28 / 17.28 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 37.45 | **15.814** | 30.155 | 0.7119 | -13.731 | 15.87 / 15.76 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 43.64 | **15.708** | 25.856 | 0.6705 | -7.939 | 15.46 / 15.97 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 38.73 | **13.240** | 14.739 | -3.1161 | 12.988 | 12.90 / 13.60 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.20 | **12.507** | 20.060 | 0.7362 | 2.596 | 12.45 / 12.56 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 31.06 | **12.415** | 14.602 | -0.3189 | 11.790 | 12.43 / 12.40 |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 961 | 11.35 | 23.33 | **12.177** | 13.081 | -7.5996 | 11.987 | 12.16 / 12.19 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.84 | **12.172** | 20.419 | 0.5415 | -5.793 | 12.22 / 12.12 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 26.46 | **10.952** | 15.667 | 0.4975 | 3.801 | 10.91 / 10.99 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 28.18 | **10.728** | 17.314 | 0.7363 | 6.119 | 10.74 / 10.71 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 36.19 | **10.593** | 14.759 | 0.6376 | 6.615 | 10.77 / 10.40 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 25.51 | **10.359** | 20.135 | 0.7131 | -2.745 | 10.13 / 10.59 |
| `OPENAQ_225615` | Meteorological stations, Nakhon Phanom | ภาคตะวันออกเฉียงเหนือ | 921 | 30.03 | 25.51 | **10.061** | 16.131 | 0.6890 | -4.522 | 10.16 / 9.97 |
