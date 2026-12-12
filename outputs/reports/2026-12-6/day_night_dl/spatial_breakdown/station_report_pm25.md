# รายงานผลการประเมินรายสถานี (PM25) — Per-Station Breakdown

> Generated: `2026-12-06T20:44:44.472084+00:00`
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
