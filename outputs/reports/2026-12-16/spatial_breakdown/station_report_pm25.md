# รายงานผลการประเมินรายสถานี (PM25) — Per-Station Breakdown

> Generated: `2026-12-16T13:15:00.263516+00:00`
> Full Per-Station CSV (ทุกสถานี): [`station_metrics_pm25.csv`](station_metrics_pm25.csv)
> Top-15 Ranking Filter: stations with `N >= 30` samples (all stations remain in CSV).

## [v1] `itransformer` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.332** | Mean Station MAE: **6.233** | Median Station RMSE: **7.119**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.27 | **3.078** | 4.043 | 0.7992 | 0.832 | 3.08 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 17.84 | **3.437** | 4.801 | 0.6870 | 1.745 | 3.44 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.79 | **3.562** | 4.648 | 0.6352 | 1.150 | 3.56 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.69 | **3.720** | 4.690 | 0.4848 | 2.112 | 3.72 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.14 | **3.750** | 4.815 | 0.6247 | 2.165 | 3.75 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.49 | **3.784** | 5.477 | 0.5539 | 1.307 | 3.78 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 22.82 | **3.787** | 5.214 | 0.8145 | -0.861 | 3.79 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 17.43 | **3.795** | 4.628 | 0.0478 | 2.988 | 3.79 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.49 | **3.819** | 4.911 | 0.8020 | 0.148 | 3.82 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.22 | **3.833** | 5.015 | 0.7329 | 2.004 | 3.83 / — |
| `OPENAQ_225689` | Phutthamonthon 1 - Borommaratchachonnani Intersection | ภาคกลางและตะวันตก | 490 | 21.80 | 23.33 | **3.870** | 5.081 | 0.8085 | 1.535 | 3.87 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 23.96 | **3.953** | 5.077 | 0.6925 | 0.385 | 3.95 / — |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 474 | 22.59 | 23.46 | **4.021** | 5.386 | 0.7380 | 0.867 | 4.02 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.12 | **4.058** | 5.307 | 0.6374 | 0.117 | 4.06 / — |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 490 | 24.60 | 23.96 | **4.063** | 5.568 | 0.7738 | -0.640 | 4.06 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 61.65 | **30.108** | 51.256 | 0.6734 | -15.586 | 30.11 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 36.63 | **18.660** | 35.807 | 0.6047 | -9.641 | 18.66 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 48.74 | **18.139** | 38.602 | 0.7049 | -3.072 | 18.14 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 34.88 | **15.497** | 30.601 | 0.1696 | 13.088 | 15.50 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 46.80 | **13.833** | 21.886 | 0.7621 | -4.262 | 13.83 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 45.91 | **13.819** | 24.124 | 0.8156 | -5.319 | 13.82 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 47.81 | **13.024** | 17.830 | 0.5601 | 11.351 | 13.02 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 43.05 | **12.565** | 20.446 | 0.7270 | 5.310 | 12.56 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 42.02 | **11.901** | 13.456 | -1.0993 | 11.862 | 11.90 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 30.31 | **11.706** | 16.642 | 0.4306 | 7.672 | 11.71 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.13 | **10.818** | 18.111 | 0.6401 | -5.616 | 10.82 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 29.73 | **10.804** | 18.496 | 0.7479 | 2.017 | 10.80 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.82 | **10.619** | 17.650 | 0.4740 | 8.514 | 10.62 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.13 | **10.517** | 12.314 | 0.0616 | 9.814 | 10.52 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 20.74 | **10.232** | 11.207 | -1.6960 | 10.232 | 10.23 / — |

## [v1] `itransformer` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.438** | Mean Station MAE: **6.471** | Median Station RMSE: **7.124**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.11 | **3.497** | 4.632 | 0.7334 | 1.671 | 3.08 / 3.92 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.30 | **3.699** | 4.641 | 0.0228 | 2.842 | 3.79 / 3.60 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.13 | **3.737** | 4.840 | 0.5736 | 1.631 | 3.56 / 3.92 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 19.78 | **3.854** | 5.356 | 0.5727 | 1.639 | 3.78 / 3.93 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 18.52 | **3.866** | 5.192 | 0.6196 | 2.302 | 3.44 / 4.37 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.42 | **3.973** | 5.292 | 0.7440 | 0.882 | 4.02 / 3.92 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.31 | **3.975** | 5.140 | 0.7217 | 2.127 | 3.83 / 4.12 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 18.08 | **3.975** | 5.237 | 0.6452 | 0.130 | 4.06 / 3.89 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.54 | **3.979** | 5.274 | 0.8110 | -0.165 | 3.79 / 4.17 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.86 | **3.999** | 5.158 | 0.7824 | 0.499 | 3.82 / 4.18 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 15.31 | **4.035** | 5.377 | 0.1884 | 0.052 | 4.12 / 3.94 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 16.88 | **4.047** | 4.989 | 0.4159 | 2.361 | 3.72 / 4.38 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.28 | **4.063** | 5.218 | 0.6623 | 0.769 | 3.95 / 4.18 |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 977 | 24.77 | 24.34 | **4.137** | 5.640 | 0.7672 | -0.432 | 4.06 / 4.21 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.24 | **4.175** | 5.371 | 0.7029 | 1.652 | 4.24 / 4.11 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 64.08 | **30.061** | 51.035 | 0.6758 | -13.271 | 30.11 / 30.01 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.32 | **18.870** | 36.099 | 0.6039 | -9.748 | 18.66 / 19.08 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 48.82 | **18.532** | 38.710 | 0.7025 | -2.673 | 18.14 / 18.93 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 41.87 | **16.133** | 17.066 | -4.5181 | 16.133 | 18.14 / 14.03 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 35.59 | **15.562** | 30.406 | 0.1867 | 13.534 | 15.50 / 15.63 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 44.32 | **14.362** | 16.304 | -2.0561 | 14.342 | 11.90 / 16.85 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 44.90 | **13.834** | 24.626 | 0.8078 | -6.281 | 13.82 / 13.85 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 48.49 | **13.730** | 21.203 | 0.7784 | -3.087 | 13.83 / 13.62 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 46.98 | **12.566** | 17.163 | 0.5891 | 10.544 | 13.02 / 12.10 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.99 | **12.345** | 17.412 | 0.3793 | 8.328 | 11.71 / 13.00 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.92 | **11.581** | 19.743 | 0.7445 | 4.314 | 12.56 / 10.58 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.27 | **11.238** | 18.408 | 0.6274 | -4.364 | 10.82 / 11.65 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.72 | **11.149** | 13.175 | -0.0737 | 10.451 | 10.52 / 11.79 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.57 | **10.977** | 18.333 | 0.4408 | 8.996 | 10.62 / 11.36 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 28.12 | **10.697** | 19.830 | 0.7217 | -0.139 | 10.80 / 10.59 |

## [v1] `itransformer` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.644** | Mean Station MAE: **6.668** | Median Station RMSE: **7.263**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.16 | **3.603** | 4.654 | -0.0032 | 2.696 | — / 3.60 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 18.04 | **3.891** | 5.166 | 0.6531 | 0.143 | — / 3.89 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.48 | **3.919** | 5.031 | 0.4985 | 2.127 | — / 3.92 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.38 | **3.924** | 5.195 | 0.7501 | 0.898 | — / 3.92 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.96 | **3.925** | 5.165 | 0.6645 | 2.529 | — / 3.92 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.08 | **3.929** | 5.225 | 0.5927 | 1.991 | — / 3.93 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.47 | **3.932** | 5.072 | 0.6952 | 1.236 | — / 3.93 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 14.86 | **3.941** | 5.296 | 0.2147 | -0.417 | — / 3.94 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 18.53 | **4.023** | 5.773 | 0.5197 | 0.832 | — / 4.02 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 21.20 | **4.112** | 5.272 | 0.7136 | 1.609 | — / 4.11 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 20.40 | **4.119** | 5.265 | 0.7105 | 2.252 | — / 4.12 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 20.66 | **4.131** | 5.865 | 0.7114 | 0.061 | — / 4.13 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.26 | **4.172** | 5.333 | 0.8075 | 0.535 | — / 4.17 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.63 | **4.177** | 5.363 | 0.6279 | 1.173 | — / 4.18 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 24.23 | **4.181** | 5.395 | 0.7628 | 0.851 | — / 4.18 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 66.50 | **30.014** | 50.814 | 0.6783 | -10.956 | — / 30.01 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 38.03 | **19.083** | 36.395 | 0.6028 | -9.857 | — / 19.08 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 48.90 | **18.934** | 38.821 | 0.7000 | -2.265 | — / 18.93 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 46.65 | **16.854** | 18.751 | -3.0119 | 16.854 | — / 16.85 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 36.33 | **15.629** | 30.206 | 0.2038 | 13.990 | — / 15.63 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 56.06 | **15.239** | 20.151 | 0.5684 | 13.512 | — / 15.24 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 43.88 | **13.849** | 25.122 | 0.8000 | -7.249 | — / 13.85 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 50.26 | **13.623** | 20.467 | 0.7951 | -1.863 | — / 13.62 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 31.68 | **13.002** | 18.168 | 0.3271 | 9.001 | — / 13.00 |
| `OPENAQ_228543` | 72nd Anniversary King Bhumibol Public Park, Uttaradit | ภาคเหนือ | 470 | 27.25 | 38.85 | **12.138** | 15.843 | 0.2873 | 11.601 | — / 12.14 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 46.12 | **12.099** | 16.454 | 0.6192 | 9.719 | — / 12.10 |
| `OPENAQ_225692` | Health Promotion Hospital Sob Pad, Lampang | ภาคเหนือ | 136 | 39.95 | 49.64 | **11.808** | 16.368 | 0.6799 | 9.698 | — / 11.81 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.32 | **11.791** | 13.995 | -0.2110 | 11.097 | — / 11.79 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 31.41 | **11.655** | 18.698 | 0.6147 | -3.123 | — / 11.65 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 40.80 | **11.453** | 12.651 | -1.1084 | 11.378 | — / 11.45 |

## [v1] `tabm` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.712** | Mean Station MAE: **7.468** | Median Station RMSE: **9.082**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 15.66 | **4.875** | 6.817 | 0.3420 | -1.918 | 4.88 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 18.76 | **4.999** | 7.366 | 0.0840 | 3.120 | 5.00 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 17.54 | **5.036** | 6.073 | 0.1364 | 2.963 | 5.04 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.39 | **5.064** | 7.367 | 0.3014 | 1.380 | 5.06 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.93 | **5.092** | 7.868 | 0.0796 | 2.746 | 5.09 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.99 | **5.145** | 7.312 | 0.4193 | 1.749 | 5.14 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 27.90 | **5.222** | 7.916 | 0.6389 | 1.320 | 5.22 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 19.43 | **5.237** | 6.899 | 0.4154 | 3.985 | 5.24 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 15.58 | **5.266** | 6.225 | -1.0126 | 4.466 | 5.27 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 25.14 | **5.321** | 7.731 | 0.4577 | 1.577 | 5.32 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.77 | **5.344** | 7.419 | 0.4155 | 2.554 | 5.34 / — |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 481 | 19.68 | 22.57 | **5.402** | 7.693 | 0.4005 | 2.883 | 5.40 / — |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 369 | 16.10 | 19.63 | **5.450** | 7.610 | 0.2136 | 3.532 | 5.45 / — |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 454 | 24.15 | 24.67 | **5.484** | 8.325 | 0.4470 | 0.516 | 5.48 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 22.71 | **5.503** | 7.573 | 0.4913 | 1.205 | 5.50 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.16 | **30.657** | 54.768 | 0.6271 | -19.081 | 30.66 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 44.96 | **19.896** | 43.885 | 0.6186 | -6.854 | 19.90 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 37.37 | **17.979** | 34.143 | 0.6406 | -8.905 | 17.98 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 46.41 | **16.955** | 26.433 | 0.6530 | -4.658 | 16.95 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 35.40 | **15.810** | 28.549 | 0.2772 | 13.613 | 15.81 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 42.64 | **15.368** | 28.797 | 0.7372 | -8.593 | 15.37 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 44.61 | **13.894** | 20.735 | 0.7192 | 6.862 | 13.89 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 31.55 | **13.413** | 19.080 | 0.2516 | 8.918 | 13.41 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 43.00 | **13.375** | 15.351 | -1.7324 | 12.835 | 13.38 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 39.65 | **12.326** | 17.023 | 0.5107 | 10.338 | 12.33 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.22 | **11.703** | 14.226 | -0.2524 | 10.908 | 11.70 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 43.72 | **11.394** | 14.431 | 0.7119 | 7.256 | 11.39 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 31.99 | **11.234** | 17.233 | 0.6742 | -2.754 | 11.23 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 29.14 | **10.943** | 19.565 | 0.7180 | 1.423 | 10.94 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 21.37 | **10.865** | 11.765 | -1.9713 | 10.866 | 10.87 / — |

## [v1] `tabm` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.820** | Mean Station MAE: **7.648** | Median Station RMSE: **9.152**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.47 | **4.479** | 6.483 | 0.2350 | 1.970 | 5.00 / 3.94 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.46 | **4.735** | 6.706 | 0.3578 | -1.176 | 4.88 / 4.59 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 18.60 | **4.890** | 6.468 | 0.4801 | 3.167 | 5.24 / 4.54 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 17.07 | **5.003** | 6.194 | 0.0995 | 2.551 | 5.04 / 4.97 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 17.18 | **5.082** | 6.730 | -0.2718 | 1.923 | 5.83 / 4.30 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.60 | **5.170** | 7.451 | 0.1731 | 2.464 | 5.09 / 5.25 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 935 | 10.99 | 15.64 | **5.366** | 6.219 | -1.0562 | 4.647 | 5.27 / 5.47 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.65 | **5.387** | 7.445 | 0.2831 | 1.699 | 5.06 / 5.71 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 27.75 | **5.433** | 7.830 | 0.6433 | 1.274 | 5.22 / 5.65 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 20.20 | **5.449** | 7.380 | 0.4087 | 1.993 | 5.14 / 5.75 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.75 | **5.475** | 7.339 | 0.4329 | 2.566 | 5.34 / 5.61 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 24.34 | **5.511** | 7.445 | 0.5465 | 0.978 | 5.54 / 5.49 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 26.23 | **5.531** | 7.614 | 0.2810 | 2.711 | 5.78 / 5.27 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 687 | 16.21 | 19.74 | **5.531** | 7.452 | 0.2166 | 3.526 | 5.45 / 5.62 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 19.67 | **5.544** | 7.451 | 0.3690 | 2.350 | 5.78 / 5.30 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 57.11 | **32.457** | 58.328 | 0.5766 | -20.237 | 30.66 / 34.26 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 45.42 | **21.764** | 46.636 | 0.5682 | -6.074 | 19.90 / 23.67 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 37.19 | **19.475** | 37.007 | 0.5837 | -9.881 | 17.98 / 21.00 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.49 | **17.733** | 27.214 | 0.6350 | -5.088 | 16.95 / 18.54 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 43.99 | **15.662** | 28.671 | 0.7395 | -7.193 | 15.37 / 15.96 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 34.71 | **15.358** | 27.990 | 0.3108 | 12.650 | 15.81 / 14.90 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 43.57 | **14.197** | 16.879 | -2.2757 | 13.590 | 13.38 / 15.03 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.79 | **13.710** | 21.417 | 0.6993 | 5.186 | 13.89 / 13.52 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 31.95 | **13.570** | 19.333 | 0.2348 | 9.296 | 13.41 / 13.73 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 40.28 | **12.538** | 17.818 | 0.4718 | 10.707 | 12.33 / 12.76 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.56 | **11.772** | 13.724 | -1.5503 | 9.928 | 9.49 / 14.26 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.99 | **11.701** | 14.845 | 0.6926 | 7.556 | 11.39 / 12.01 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 28.14 | **11.479** | 22.051 | 0.6559 | -0.120 | 10.94 / 12.03 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 31.45 | **11.468** | 17.930 | 0.6465 | -3.183 | 11.23 / 11.70 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.47 | **11.378** | 13.883 | -0.1923 | 10.196 | 11.70 / 11.05 |

## [v1] `tabm` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.919** | Mean Station MAE: **7.896** | Median Station RMSE: **9.202**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.14 | **3.943** | 5.423 | 0.4173 | 0.784 | — / 3.94 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 15.05 | **4.305** | 5.323 | 0.2065 | -0.227 | — / 4.30 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.76 | **4.535** | 5.996 | 0.5478 | 2.330 | — / 4.54 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.30 | **4.589** | 6.588 | 0.3744 | -0.401 | — / 4.59 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 16.58 | **4.968** | 6.317 | 0.0615 | 2.129 | — / 4.97 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 404 | 18.09 | 20.26 | **5.253** | 6.984 | 0.2722 | 2.165 | — / 5.25 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 22.80 | **5.255** | 7.238 | 0.5604 | 2.204 | — / 5.25 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.82 | **5.273** | 7.203 | 0.3290 | 2.365 | — / 5.27 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.62 | **5.304** | 6.896 | 0.4364 | 1.379 | — / 5.30 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 54 | 19.07 | 20.65 | **5.340** | 8.988 | -0.2192 | 1.581 | — / 5.34 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 19.21 | **5.401** | 6.476 | -0.9430 | 4.743 | — / 5.40 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 470 | 11.89 | 15.64 | **5.405** | 6.858 | -1.0944 | 3.749 | — / 5.41 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 462 | 10.86 | 15.70 | **5.470** | 6.212 | -1.1068 | 4.833 | — / 5.47 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.76 | **5.487** | 7.150 | 0.5833 | 0.385 | — / 5.49 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.59 | **5.499** | 7.259 | 0.5122 | 2.110 | — / 5.50 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 56.06 | **34.257** | 61.684 | 0.5259 | -21.393 | — / 34.26 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 45.88 | **23.672** | 49.287 | 0.5164 | -5.277 | — / 23.67 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.01 | **20.999** | 39.713 | 0.5271 | -10.875 | — / 21.00 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.59 | **18.544** | 28.004 | 0.6164 | -5.535 | — / 18.54 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 45.35 | **15.958** | 28.545 | 0.7418 | -5.783 | — / 15.96 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 44.15 | **15.030** | 18.296 | -2.8197 | 14.355 | — / 15.03 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 34.00 | **14.896** | 27.407 | 0.3445 | 11.666 | — / 14.90 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 42.75 | **14.262** | 16.156 | -2.4386 | 13.325 | — / 14.26 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 32.37 | **13.733** | 19.589 | 0.2178 | 9.685 | — / 13.73 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.95 | **13.524** | 22.087 | 0.6790 | 3.486 | — / 13.52 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 50.54 | **13.273** | 18.464 | 0.6377 | 7.988 | — / 13.27 |
| `OPENAQ_225626` | Non-Formal Education Centre, Mea Sot | ภาคเหนือ | 128 | 37.68 | 43.57 | **13.095** | 17.850 | 0.3230 | 5.882 | — / 13.10 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 40.96 | **12.761** | 18.620 | 0.4318 | 11.095 | — / 12.76 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 27.11 | **12.027** | 24.332 | 0.5971 | -1.698 | — / 12.03 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 44.27 | **12.014** | 15.256 | 0.6727 | 7.863 | — / 12.01 |

## [v1] `temporal_ir_net` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.417** | Mean Station MAE: **6.315** | Median Station RMSE: **7.248**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 16.00 | **3.309** | 4.061 | 0.2667 | 1.555 | 3.31 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 13.65 | **3.735** | 4.709 | -0.1519 | 2.530 | 3.73 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 23.94 | **3.936** | 5.431 | 0.6481 | 0.371 | 3.94 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.16 | **3.990** | 5.223 | 0.7104 | 0.949 | 3.99 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.11 | **4.002** | 5.262 | 0.5326 | 0.471 | 4.00 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 16.12 | **4.022** | 5.313 | 0.5430 | 1.139 | 4.02 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 17.99 | **4.036** | 5.423 | 0.6787 | 0.582 | 4.04 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.89 | **4.051** | 5.309 | 0.6537 | 2.451 | 4.05 / — |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 490 | 20.25 | 21.25 | **4.097** | 5.313 | 0.7648 | 1.002 | 4.10 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.61 | **4.124** | 5.745 | 0.6526 | 1.112 | 4.12 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 15.69 | **4.136** | 5.333 | 0.3339 | 1.109 | 4.14 / — |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 19.62 | 19.73 | **4.188** | 5.801 | 0.6935 | 0.105 | 4.19 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 21.80 | **4.240** | 5.604 | 0.7421 | -1.536 | 4.24 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.34 | **4.253** | 5.684 | 0.6490 | 1.098 | 4.25 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 16.95 | **4.256** | 5.543 | 0.4146 | 2.146 | 4.26 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 56.20 | **32.124** | 56.396 | 0.6046 | -21.037 | 32.12 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 49.87 | **17.993** | 38.285 | 0.7098 | -1.947 | 17.99 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 42.33 | **17.982** | 31.473 | 0.6946 | -3.942 | 17.98 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 35.65 | **15.954** | 30.138 | 0.1945 | 13.864 | 15.95 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 53.09 | **14.169** | 22.353 | 0.8417 | 1.859 | 14.17 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 46.74 | **13.696** | 22.619 | 0.6659 | 8.992 | 13.70 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.86 | **12.247** | 14.249 | -0.2565 | 11.548 | 12.25 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 46.14 | **11.824** | 16.733 | 0.6126 | 9.675 | 11.82 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.29 | **11.813** | 20.714 | 0.5292 | -6.460 | 11.81 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 48.93 | **11.581** | 17.410 | 0.8495 | -2.137 | 11.58 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.12 | **11.223** | 15.847 | 0.4837 | 6.488 | 11.22 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 38.48 | **10.970** | 16.765 | 0.5254 | 9.175 | 10.97 / — |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 469 | 22.74 | 30.89 | **10.167** | 18.263 | 0.1921 | 8.155 | 10.17 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 20.51 | **10.006** | 10.549 | -1.3885 | 10.006 | 10.01 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 20.69 | **9.786** | 10.483 | -4.5710 | 9.477 | 9.79 / — |

## [v1] `temporal_ir_net` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.567** | Mean Station MAE: **6.471** | Median Station RMSE: **7.370**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.34 | **2.920** | 3.716 | 0.3734 | 0.885 | 3.31 / 2.53 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.74 | **3.849** | 5.155 | 0.5163 | 0.234 | 4.00 / 3.69 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.80 | **4.009** | 5.283 | 0.6532 | 2.363 | 4.05 / 3.96 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.02 | **4.019** | 5.420 | 0.6358 | 0.502 | 3.94 / 4.11 |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 342 | 22.02 | 23.10 | **4.232** | 5.811 | 0.6665 | 1.076 | 4.12 / 5.21 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 17.86 | **4.234** | 5.584 | 0.6456 | 0.542 | 4.04 / 4.43 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.39 | **4.266** | 5.458 | 0.6863 | 1.212 | 3.99 / 4.55 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.32 | **4.303** | 5.728 | 0.7315 | -1.042 | 4.24 / 4.37 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 977 | 19.66 | 20.29 | **4.304** | 5.788 | 0.6944 | 0.634 | 4.19 / 4.42 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 960 | 18.91 | 21.05 | **4.332** | 5.602 | 0.5744 | 2.141 | 4.74 / 3.92 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 20.65 | **4.345** | 5.794 | 0.7026 | -0.850 | 4.26 / 4.43 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 24.39 | **4.364** | 5.474 | 0.7916 | 0.262 | 4.42 / 4.30 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.82 | **4.378** | 5.783 | 0.6943 | 1.285 | 4.53 / 4.22 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.97 | **4.431** | 5.763 | 0.7743 | 0.264 | 4.57 / 4.29 |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 977 | 20.32 | 22.16 | **4.471** | 5.668 | 0.7332 | 1.840 | 4.10 / 4.85 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 55.25 | **32.627** | 57.591 | 0.5872 | -22.099 | 32.12 / 33.13 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 48.81 | **18.820** | 40.541 | 0.6737 | -2.677 | 17.99 / 19.66 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 41.71 | **17.754** | 31.821 | 0.6922 | -5.362 | 17.98 / 17.52 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 34.24 | **14.435** | 28.397 | 0.2906 | 12.176 | 15.95 / 12.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 50.92 | **14.174** | 22.965 | 0.8329 | -0.258 | 14.17 / 14.18 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 40.29 | **12.564** | 20.109 | 0.3272 | 10.713 | 10.97 / 14.24 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 44.22 | **12.453** | 21.557 | 0.6954 | 6.609 | 13.70 / 11.19 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.77 | **12.205** | 14.281 | -0.2616 | 11.495 | 12.25 / 12.16 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 46.09 | **12.003** | 16.729 | 0.6097 | 9.660 | 11.82 / 12.19 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 49.12 | **11.705** | 17.833 | 0.8433 | -2.458 | 11.58 / 11.83 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.01 | **11.586** | 20.095 | 0.5560 | -5.631 | 11.81 / 11.36 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.23 | **11.330** | 15.919 | 0.4812 | 6.570 | 11.22 / 11.44 |
| `OPENAQ_228541` | 60th Anniversary Queen Sirikit Public Park, Loei | ภาคตะวันออกเฉียงเหนือ | 846 | 26.76 | 34.23 | **10.121** | 15.632 | 0.5200 | 7.476 | 9.23 / 11.01 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.53 | **10.074** | 11.232 | -1.3904 | 9.790 | 9.65 / 10.52 |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 936 | 22.80 | 30.24 | **9.666** | 17.615 | 0.2514 | 7.442 | 10.17 / 9.16 |

## [v1] `temporal_ir_net` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.667** | Mean Station MAE: **6.621** | Median Station RMSE: **7.445**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 14.68 | **2.530** | 3.335 | 0.4846 | 0.216 | — / 2.53 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 15.35 | **3.692** | 5.043 | 0.4961 | -0.011 | — / 3.69 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 20.19 | **3.916** | 5.198 | 0.6118 | 1.302 | — / 3.92 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.70 | **3.965** | 5.256 | 0.6526 | 2.273 | — / 3.96 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.09 | **4.107** | 5.408 | 0.6217 | 0.639 | — / 4.11 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.33 | **4.223** | 5.584 | 0.7113 | 0.853 | — / 4.22 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 23.00 | **4.294** | 5.656 | 0.7835 | -0.727 | — / 4.29 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 24.56 | **4.300** | 5.387 | 0.7984 | 0.418 | — / 4.30 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.54 | **4.333** | 6.128 | 0.4589 | -1.164 | — / 4.33 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 24.95 | **4.340** | 6.172 | 0.7762 | -1.416 | — / 4.34 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.83 | **4.366** | 5.851 | 0.7210 | -0.546 | — / 4.37 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.86 | **4.420** | 5.775 | 0.6953 | 1.165 | — / 4.42 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 21.21 | **4.428** | 5.811 | 0.7011 | -0.287 | — / 4.43 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.74 | **4.435** | 5.741 | 0.6094 | 0.502 | — / 4.43 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.84 | **4.528** | 5.968 | 0.6712 | 0.630 | — / 4.53 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 54.30 | **33.131** | 58.762 | 0.5698 | -23.160 | — / 33.13 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 47.74 | **19.664** | 42.721 | 0.6366 | -3.422 | — / 19.66 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 41.08 | **17.522** | 32.172 | 0.6897 | -6.808 | — / 17.52 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 42.20 | **14.245** | 23.117 | 0.1241 | 12.335 | — / 14.24 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 48.74 | **14.179** | 23.566 | 0.8240 | -2.389 | — / 14.18 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 32.79 | **12.884** | 26.501 | 0.3871 | 10.451 | — / 12.88 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 46.05 | **12.185** | 16.725 | 0.6066 | 9.645 | — / 12.19 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.67 | **12.163** | 14.313 | -0.2668 | 11.442 | — / 12.16 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 49.33 | **11.834** | 18.263 | 0.8369 | -2.793 | — / 11.83 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 41.15 | **11.650** | 14.250 | -1.3170 | 11.352 | — / 11.65 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.34 | **11.441** | 15.993 | 0.4786 | 6.654 | — / 11.44 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 29.72 | **11.361** | 19.462 | 0.5826 | -4.810 | — / 11.36 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.66 | **11.192** | 20.424 | 0.7255 | 4.192 | — / 11.19 |
| `OPENAQ_228541` | 60th Anniversary Queen Sirikit Public Park, Loei | ภาคตะวันออกเฉียงเหนือ | 423 | 26.54 | 34.97 | **11.011** | 16.777 | 0.4424 | 8.430 | — / 11.01 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 24.38 | **10.495** | 40.763 | 0.0237 | -0.170 | — / 10.49 |

## [v1] `temporal_ir_net` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.712** | Mean Station MAE: **6.612** | Median Station RMSE: **7.389**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.16 | **3.497** | 4.446 | 0.1032 | 2.701 | 3.40 / 3.60 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.08 | **3.818** | 4.797 | 0.7140 | 1.648 | 3.81 / 3.82 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.87 | **3.948** | 5.198 | 0.5083 | 1.372 | 3.87 / 4.03 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 24.62 | **4.015** | 5.789 | 0.8050 | -1.855 | 4.09 / 3.94 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 23.81 | **4.137** | 5.495 | 0.6255 | 0.300 | 4.14 / 4.13 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.12 | **4.174** | 6.014 | 0.4834 | -0.521 | 4.20 / 4.15 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 23.29 | **4.357** | 5.677 | 0.7044 | 2.553 | 4.34 / 4.38 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.57 | **4.417** | 5.743 | 0.7302 | -0.783 | 4.42 / 4.42 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.00 | **4.479** | 5.649 | 0.6639 | 1.820 | 4.44 / 4.51 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.42 | **4.481** | 5.939 | 0.5438 | -0.530 | 4.43 / 4.54 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.55 | **4.489** | 5.676 | 0.6338 | 1.231 | 4.48 / 4.50 |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 977 | 20.32 | 22.04 | **4.515** | 5.727 | 0.7277 | 1.718 | 4.49 / 4.54 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 22.95 | **4.518** | 5.980 | 0.6666 | 0.481 | 4.51 / 4.52 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.74 | **4.535** | 5.903 | 0.6543 | 1.176 | 4.48 / 4.59 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 22.98 | **4.550** | 6.075 | 0.5377 | -1.385 | 4.55 / 4.55 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 56.14 | **31.165** | 55.168 | 0.6212 | -21.204 | 30.66 / 31.67 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 45.89 | **19.100** | 42.544 | 0.6406 | -5.605 | 18.98 / 19.22 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 40.68 | **17.623** | 32.251 | 0.6838 | -6.396 | 17.33 / 17.92 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 35.52 | **14.873** | 27.816 | 0.3194 | 13.456 | 14.84 / 14.91 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 45.96 | **14.465** | 24.901 | 0.8035 | -5.225 | 14.29 / 14.64 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 48.33 | **13.050** | 20.499 | 0.7929 | -3.254 | 12.78 / 13.33 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.92 | **12.314** | 14.363 | -0.2762 | 11.646 | 12.40 / 12.23 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 43.50 | **11.795** | 20.649 | 0.7205 | 5.898 | 11.64 / 11.95 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.17 | **11.483** | 16.344 | 0.4531 | 7.508 | 11.50 / 11.47 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.75 | **11.213** | 19.293 | 0.5907 | -5.888 | 11.29 / 11.14 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 39.13 | **10.550** | 15.620 | 0.5941 | 9.552 | 10.74 / 10.35 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.52 | **10.348** | 14.562 | 0.7042 | 7.084 | 10.28 / 10.42 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 20.59 | **10.073** | 10.882 | -1.4354 | 10.072 | 9.93 / 10.23 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 909 | 23.46 | 26.24 | **9.996** | 35.475 | 0.0431 | 2.786 | 9.03 / 11.01 |
| `OPENAQ_1993935` | Nong Bua Lamphu Provincial Administrative Organization | ภาคตะวันออกเฉียงเหนือ | 967 | 19.87 | 28.65 | **9.777** | 14.489 | 0.0936 | 8.780 | 9.79 / 9.77 |

## [v1] `tft_lite` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.621** | Mean Station MAE: **6.411** | Median Station RMSE: **7.421**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.34 | **2.594** | 3.151 | 0.5586 | 0.887 | 2.59 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 12.97 | **3.179** | 4.105 | 0.1249 | 1.856 | 3.18 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.40 | **3.518** | 4.820 | 0.7146 | 0.958 | 3.52 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.08 | **3.818** | 5.316 | 0.8372 | -0.503 | 3.82 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.49 | **4.105** | 5.501 | 0.6388 | 0.916 | 4.11 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.18 | **4.110** | 5.437 | 0.7573 | -0.158 | 4.11 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 15.97 | **4.170** | 5.676 | 0.0932 | 0.744 | 4.17 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.83 | **4.194** | 5.849 | 0.4224 | 2.185 | 4.19 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 24.20 | **4.288** | 5.642 | 0.7828 | 0.518 | 4.29 / — |
| `OPENAQ_225691` | Ma Charean Roadside, Petcha Kasem 8, Nong Khaem | ภาคกลางและตะวันตก | 490 | 23.68 | 24.57 | **4.317** | 5.781 | 0.7616 | 0.890 | 4.32 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 20.15 | **4.423** | 6.070 | 0.4521 | 1.973 | 4.42 / — |
| `OPENAQ_225643` | Bangkok University Rangsit Campus | ภาคกลางและตะวันตก | 459 | 26.43 | 26.43 | **4.460** | 5.813 | 0.7665 | -0.006 | 4.46 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.50 | **4.467** | 5.813 | 0.7003 | -0.003 | 4.47 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 15.27 | **4.523** | 5.436 | -0.2752 | 3.174 | 4.52 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 18.96 | **4.542** | 6.560 | 0.3906 | 1.387 | 4.54 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 58.44 | **29.721** | 52.724 | 0.6544 | -18.800 | 29.72 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 48.63 | **21.811** | 44.236 | 0.6125 | -3.185 | 21.81 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 42.30 | **17.596** | 31.474 | 0.6946 | -3.977 | 17.60 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 36.17 | **16.457** | 30.401 | 0.1804 | 14.378 | 16.46 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 49.70 | **13.484** | 20.404 | 0.7932 | -1.365 | 13.48 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 47.85 | **13.469** | 22.892 | 0.8339 | -3.383 | 13.47 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 46.47 | **13.386** | 22.437 | 0.6712 | 8.723 | 13.39 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 30.96 | **12.453** | 17.382 | 0.3788 | 8.321 | 12.45 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 30.14 | **11.744** | 19.165 | 0.5970 | -4.602 | 11.74 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.29 | **10.928** | 13.270 | -0.0898 | 9.970 | 10.93 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 20.99 | **10.090** | 11.160 | -5.3139 | 9.782 | 10.09 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 38.69 | **9.912** | 11.705 | -0.5886 | 8.532 | 9.91 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 36.87 | **9.750** | 14.047 | 0.6669 | 7.559 | 9.75 / — |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 470 | 29.53 | 32.52 | **9.561** | 16.146 | 0.4184 | 2.996 | 9.56 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 42.53 | **9.485** | 12.441 | 0.7858 | 6.065 | 9.48 / — |

## [v1] `tft_lite` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.650** | Mean Station MAE: **6.613** | Median Station RMSE: **7.639**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 16.36 | **3.272** | 4.001 | 0.2735 | 1.907 | 2.59 / 3.95 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.47 | **3.453** | 4.612 | 0.7357 | 1.039 | 3.52 / 3.39 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.31 | **4.036** | 5.411 | 0.4670 | 1.810 | 4.19 / 3.87 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.82 | **4.124** | 5.465 | 0.6296 | 1.303 | 4.11 / 4.14 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.34 | **4.203** | 5.609 | 0.7426 | -1.024 | 4.11 / 4.30 |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 935 | 10.99 | 14.41 | **4.335** | 5.149 | -0.4095 | 3.417 | 3.18 / 5.52 |
| `OPENAQ_225691` | Ma Charean Roadside, Petcha Kasem 8, Nong Khaem | ภาคกลางและตะวันตก | 978 | 23.82 | 24.43 | **4.409** | 5.890 | 0.7560 | 0.610 | 4.32 / 4.50 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 18.82 | **4.425** | 6.285 | 0.4359 | 1.184 | 4.54 / 4.30 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 24.96 | **4.427** | 6.140 | 0.7807 | -1.511 | 3.82 / 5.05 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 21.28 | **4.491** | 5.956 | 0.8037 | 2.180 | 4.55 / 4.43 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 15.36 | **4.515** | 5.420 | -0.2129 | 3.068 | 4.52 / 4.38 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.11 | **4.608** | 5.981 | 0.7569 | 0.405 | 4.29 / 4.93 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 951 | 11.77 | 15.04 | **4.629** | 5.810 | -0.4772 | 3.263 | 5.25 / 3.99 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.24 | **4.635** | 6.176 | 0.4320 | 2.098 | 4.42 / 4.86 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.28 | **4.648** | 5.972 | 0.6841 | -0.225 | 4.47 / 4.83 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 62.35 | **29.227** | 50.867 | 0.6780 | -14.999 | 29.72 / 28.73 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 50.65 | **20.685** | 42.120 | 0.6478 | -0.840 | 21.81 / 19.54 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 43.62 | **17.532** | 31.106 | 0.7059 | -3.451 | 17.60 / 17.47 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 36.83 | **16.568** | 31.385 | 0.1335 | 14.772 | 16.46 / 16.68 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 46.98 | **13.604** | 22.435 | 0.6701 | 9.372 | 13.39 / 13.83 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 48.68 | **13.383** | 22.929 | 0.8334 | -2.503 | 13.47 / 13.30 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 51.41 | **12.956** | 19.380 | 0.8149 | -0.175 | 13.48 / 12.41 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.18 | **12.134** | 17.110 | 0.4006 | 7.522 | 12.45 / 11.81 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.82 | **11.811** | 19.385 | 0.5868 | -3.820 | 11.74 / 11.88 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 39.35 | **11.670** | 18.076 | 0.4564 | 9.773 | 9.75 / 13.70 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 44.68 | **11.134** | 14.817 | 0.6938 | 8.242 | 9.48 / 12.82 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 29.36 | **11.081** | 13.592 | -0.1428 | 10.092 | 10.93 / 11.23 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.47 | **10.781** | 12.286 | -1.8600 | 9.732 | 12.38 / 9.10 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 935 | 29.42 | 33.80 | **10.345** | 17.511 | 0.3176 | 4.378 | 9.56 / 11.14 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 38.43 | **9.886** | 12.373 | -0.7602 | 8.455 | 9.91 / 9.86 |

## [v1] `tft_lite` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.801** | Mean Station MAE: **6.832** | Median Station RMSE: **7.677**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.55 | **3.386** | 4.389 | 0.7577 | 1.121 | — / 3.39 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.78 | **3.874** | 4.919 | 0.5205 | 1.423 | — / 3.87 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.39 | **3.950** | 4.700 | -0.0235 | 2.927 | — / 3.95 |
| `OPENAQ_5554538` | Pattani Provincial Forestry Center | ภาคใต้ | 470 | 11.89 | 14.15 | **3.994** | 5.132 | -0.1729 | 2.262 | — / 3.99 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.16 | **4.145** | 5.427 | 0.6190 | 1.709 | — / 4.14 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 22.23 | **4.291** | 5.474 | 0.6912 | 2.639 | — / 4.29 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.48 | **4.296** | 5.777 | 0.7280 | -1.894 | — / 4.30 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 18.67 | **4.302** | 5.984 | 0.4840 | 0.972 | — / 4.30 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 20.52 | **4.367** | 5.628 | 0.7107 | 0.824 | — / 4.37 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.80 | **4.433** | 6.169 | 0.7880 | 1.685 | — / 4.43 |
| `OPENAQ_225691` | Ma Charean Roadside, Petcha Kasem 8, Nong Khaem | ภาคกลางและตะวันตก | 488 | 23.97 | 24.30 | **4.502** | 5.998 | 0.7504 | 0.329 | — / 4.50 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.16 | **4.685** | 5.954 | 0.5800 | 0.919 | — / 4.68 |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 453 | 23.81 | 23.41 | **4.721** | 6.331 | 0.6487 | -0.401 | — / 4.72 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.98 | **4.732** | 6.072 | 0.6596 | 0.764 | — / 4.73 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 471 | 18.17 | 19.67 | **4.733** | 5.874 | 0.6256 | 1.500 | — / 4.73 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 66.26 | **28.733** | 48.941 | 0.7016 | -11.197 | — / 28.73 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 52.72 | **19.536** | 39.843 | 0.6839 | 1.555 | — / 19.54 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 44.97 | **17.466** | 30.728 | 0.7169 | -2.914 | — / 17.47 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 37.51 | **16.681** | 32.361 | 0.0861 | 15.174 | — / 16.68 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 47.50 | **13.826** | 22.432 | 0.6689 | 10.030 | — / 13.83 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 41.97 | **13.695** | 21.522 | 0.2408 | 12.108 | — / 13.70 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 49.51 | **13.297** | 22.966 | 0.8329 | -1.618 | — / 13.30 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 46.87 | **12.818** | 16.903 | 0.5982 | 10.466 | — / 12.82 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 53.19 | **12.407** | 18.253 | 0.8370 | 1.064 | — / 12.41 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 31.48 | **11.877** | 19.601 | 0.5766 | -3.045 | — / 11.88 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.39 | **11.807** | 16.827 | 0.4228 | 6.702 | — / 11.81 |
| `OPENAQ_228541` | 60th Anniversary Queen Sirikit Public Park, Loei | ภาคตะวันออกเฉียงเหนือ | 423 | 26.54 | 36.60 | **11.708** | 17.164 | 0.4164 | 10.066 | — / 11.71 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 27.20 | **11.604** | 40.675 | 0.0279 | 2.652 | — / 11.60 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 29.44 | **11.235** | 13.911 | -0.1965 | 10.217 | — / 11.23 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 35.09 | **11.137** | 18.791 | 0.2163 | 5.776 | — / 11.14 |

## [v2] `ir_hybrid` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.372** | Mean Station MAE: **6.421** | Median Station RMSE: **7.229**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 14.85 | **2.357** | 3.036 | 0.5902 | 0.398 | 2.36 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.04 | **3.734** | 5.237 | 0.6630 | 1.593 | 3.73 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.68 | **3.748** | 5.059 | 0.5680 | 1.032 | 3.75 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 23.74 | **3.882** | 5.310 | 0.6635 | 0.171 | 3.88 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.27 | **4.142** | 5.278 | 0.7042 | 1.061 | 4.14 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 16.88 | **4.144** | 5.847 | 0.5159 | -0.692 | 4.14 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 15.72 | **4.147** | 5.265 | 0.3508 | 1.136 | 4.15 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.77 | **4.166** | 5.515 | 0.6677 | 1.369 | 4.17 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 15.02 | **4.175** | 5.025 | -0.0898 | 2.927 | 4.17 / — |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 490 | 20.25 | 21.19 | **4.217** | 5.542 | 0.7441 | 0.936 | 4.22 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.12 | **4.225** | 5.679 | 0.5849 | -0.887 | 4.22 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.43 | **4.261** | 6.012 | 0.4626 | 1.245 | 4.26 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.91 | **4.305** | 5.898 | 0.6339 | 1.409 | 4.30 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 23.49 | **4.309** | 5.799 | 0.6694 | 0.798 | 4.31 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 20.77 | **4.315** | 5.791 | 0.7026 | -0.740 | 4.32 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 46.15 | **40.939** | 75.310 | 0.2950 | -31.081 | 40.94 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 40.15 | **24.162** | 54.886 | 0.4035 | -11.669 | 24.16 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 38.29 | **20.166** | 37.732 | 0.5611 | -7.982 | 20.17 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 40.26 | **19.694** | 37.846 | 0.5461 | -10.965 | 19.69 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 42.89 | **15.544** | 27.418 | 0.6266 | -8.172 | 15.54 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 26.82 | **13.348** | 22.716 | 0.5424 | 5.035 | 13.35 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 38.76 | **12.765** | 22.466 | 0.6704 | 1.012 | 12.77 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 22.65 | **12.145** | 13.355 | -2.8283 | 12.145 | 12.14 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.51 | **11.367** | 15.994 | 0.4741 | 5.872 | 11.37 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.16 | **10.950** | 20.894 | 0.6784 | 0.449 | 10.95 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.30 | **10.879** | 12.983 | -0.0430 | 9.981 | 10.88 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.98 | **10.784** | 18.320 | 0.6317 | -4.768 | 10.78 / — |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 479 | 37.58 | 29.38 | **10.624** | 26.099 | 0.6272 | -8.199 | 10.62 / — |
| `OPENAQ_225674` | Municipality Office, Nan | ภาคเหนือ | 437 | 39.36 | 36.05 | **9.555** | 15.972 | 0.7540 | -3.306 | 9.55 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 41.24 | **9.302** | 12.454 | 0.7854 | 4.780 | 9.30 / — |

## [v2] `ir_hybrid` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.470** | Mean Station MAE: **6.561** | Median Station RMSE: **7.337**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 14.06 | **2.397** | 3.172 | 0.5434 | -0.400 | 2.36 / 2.44 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.77 | **3.597** | 4.915 | 0.6998 | 1.337 | 3.73 / 3.46 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.65 | **3.661** | 4.971 | 0.5502 | 1.146 | 3.75 / 3.57 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 23.91 | **3.897** | 5.204 | 0.6641 | 0.393 | 3.88 / 3.91 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.30 | **4.177** | 5.344 | 0.6993 | 1.121 | 4.14 / 4.21 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 15.15 | **4.211** | 5.079 | -0.0650 | 2.862 | 4.17 / 4.77 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.55 | **4.228** | 5.468 | 0.6601 | 1.232 | 4.17 / 4.29 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 15.79 | **4.236** | 5.356 | 0.3268 | 1.270 | 4.15 / 4.33 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.41 | **4.245** | 5.920 | 0.4995 | -1.230 | 4.14 / 4.35 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.84 | **4.278** | 5.693 | 0.7037 | 1.305 | 4.37 / 4.19 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.01 | **4.290** | 5.791 | 0.5662 | -0.935 | 4.22 / 4.36 |
| `OPENAQ_368408` | Phra Nakhon Park | ภาคกลางและตะวันตก | 938 | 17.44 | 19.08 | **4.316** | 5.722 | 0.6919 | 1.639 | 4.36 / 4.27 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.48 | **4.364** | 5.723 | 0.7774 | -0.220 | 4.48 / 4.24 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.05 | **4.364** | 5.747 | 0.7073 | -0.449 | 4.32 / 4.41 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.57 | **4.373** | 5.788 | 0.7260 | -1.786 | 4.44 / 4.30 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 47.25 | **40.216** | 74.133 | 0.3160 | -30.093 | 40.94 / 39.49 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 41.15 | **24.042** | 54.222 | 0.4163 | -10.340 | 24.16 / 23.92 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 38.48 | **19.840** | 37.577 | 0.5708 | -8.587 | 20.17 / 19.51 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 40.91 | **19.133** | 36.964 | 0.5670 | -10.267 | 19.69 / 18.57 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 44.47 | **15.708** | 27.006 | 0.6405 | -7.117 | 15.54 / 15.88 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 27.21 | **12.955** | 22.780 | 0.5435 | 5.149 | 13.35 / 12.55 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 38.23 | **12.135** | 22.181 | 0.6775 | 0.628 | 12.77 / 11.50 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.68 | **11.791** | 16.646 | 0.4327 | 7.026 | 11.37 / 12.23 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.19 | **11.658** | 13.807 | -0.1793 | 10.917 | 10.88 / 12.45 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 21.80 | **11.289** | 12.507 | -2.2168 | 11.289 | 12.14 / 10.34 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.02 | **11.275** | 19.477 | 0.5828 | -5.616 | 10.78 / 11.76 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.93 | **11.078** | 14.067 | -1.2752 | 9.949 | 9.10 / 13.09 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 28.01 | **11.005** | 21.319 | 0.6784 | -0.245 | 10.95 / 11.06 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 955 | 37.62 | 30.66 | **10.793** | 25.970 | 0.6347 | -6.963 | 10.62 / 10.96 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.36 | **10.458** | 13.363 | -0.6422 | -9.928 | 11.16 / 9.75 |

## [v2] `ir_hybrid` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.618** | Mean Station MAE: **6.708** | Median Station RMSE: **7.498**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 13.27 | **2.437** | 3.303 | 0.4946 | -1.198 | — / 2.44 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.50 | **3.457** | 4.561 | 0.7383 | 1.075 | — / 3.46 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.62 | **3.572** | 4.879 | 0.5282 | 1.264 | — / 3.57 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.08 | **3.913** | 5.091 | 0.6648 | 0.626 | — / 3.91 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 20.39 | **4.080** | 5.397 | 0.5815 | 1.502 | — / 4.08 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.70 | **4.186** | 5.548 | 0.7151 | 1.227 | — / 4.19 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.33 | **4.213** | 5.411 | 0.6943 | 1.183 | — / 4.21 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 23.01 | **4.244** | 5.662 | 0.7830 | -0.711 | — / 4.24 |
| `OPENAQ_368408` | Phra Nakhon Park | ภาคกลางและตะวันตก | 465 | 17.36 | 18.94 | **4.271** | 5.662 | 0.6974 | 1.576 | — / 4.27 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.33 | **4.291** | 5.421 | 0.6517 | 1.094 | — / 4.29 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.72 | **4.304** | 5.721 | 0.7333 | -1.656 | — / 4.30 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 15.86 | **4.328** | 5.447 | 0.3020 | 1.407 | — / 4.33 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 24.44 | **4.343** | 5.800 | 0.7069 | -0.767 | — / 4.34 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 15.91 | **4.350** | 5.995 | 0.4820 | -1.791 | — / 4.35 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 16.91 | **4.357** | 5.903 | 0.5469 | -0.984 | — / 4.36 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 48.35 | **39.493** | 72.937 | 0.3372 | -29.105 | — / 39.49 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 42.18 | **23.919** | 53.535 | 0.4294 | -8.983 | — / 23.92 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 38.68 | **19.508** | 37.418 | 0.5802 | -9.204 | — / 19.51 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 41.57 | **18.568** | 36.055 | 0.5881 | -9.564 | — / 18.57 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.10 | **15.878** | 26.569 | 0.6547 | -6.018 | — / 15.88 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 42.04 | **13.086** | 16.741 | -2.1978 | 12.248 | — / 13.09 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 27.60 | **12.553** | 22.845 | 0.5446 | 5.264 | — / 12.55 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 31.09 | **12.449** | 14.597 | -0.3174 | 11.867 | — / 12.45 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 30.89 | **12.226** | 17.290 | 0.3906 | 8.211 | — / 12.23 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 28.07 | **11.761** | 20.560 | 0.5342 | -6.457 | — / 11.76 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 48.77 | **11.647** | 16.141 | 0.7231 | 6.225 | — / 11.65 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 37.70 | **11.497** | 21.889 | 0.6847 | 0.239 | — / 11.50 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 27.86 | **11.062** | 21.744 | 0.6783 | -0.953 | — / 11.06 |
| `OPENAQ_225567` | Maesai Health Office | ภาคเหนือ | 476 | 37.67 | 31.95 | **10.962** | 25.839 | 0.6420 | -5.719 | — / 10.96 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 44.02 | **10.872** | 14.369 | 0.7096 | 7.615 | — / 10.87 |

## [v2] `ir_hybrid` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.619** | Mean Station MAE: **6.552** | Median Station RMSE: **7.423**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 14.16 | **2.759** | 3.469 | 0.4538 | -0.293 | 2.77 / 2.75 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.70 | **3.579** | 4.657 | 0.7305 | 1.269 | 3.58 / 3.58 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.89 | **3.804** | 5.003 | 0.5445 | 1.386 | 3.81 / 3.79 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 23.32 | **4.020** | 5.254 | 0.6577 | -0.190 | 4.04 / 4.00 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.40 | **4.094** | 5.457 | 0.7269 | 1.664 | 4.10 / 4.09 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.11 | **4.217** | 5.365 | 0.6729 | 0.783 | 4.19 / 4.24 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.33 | **4.317** | 5.672 | 0.7368 | -1.031 | 4.34 / 4.29 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.02 | **4.332** | 5.448 | 0.6874 | 0.843 | 4.30 / 4.36 |
| `OPENAQ_228544` | Meteorological stations, Sakon Nakhon | ภาคตะวันออกเฉียงเหนือ | 954 | 18.57 | 20.36 | **4.352** | 6.040 | 0.8230 | 1.794 | 4.36 / 4.35 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.66 | **4.353** | 6.215 | 0.4483 | -0.977 | 4.41 / 4.29 |
| `OPENAQ_1650686` | Mueang Chaiyaphum Municipality Stadium | ภาคตะวันออกเฉียงเหนือ | 949 | 20.56 | 21.88 | **4.357** | 6.623 | 0.7737 | 1.321 | 4.41 / 4.31 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 15.67 | **4.447** | 5.470 | 0.2978 | 1.154 | 4.39 / 4.51 |
| `OPENAQ_225595` | Bang Bon 5 Market | ภาคกลางและตะวันตก | 976 | 21.53 | 22.23 | **4.478** | 5.739 | 0.6501 | 0.695 | 4.47 / 4.48 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.61 | **4.495** | 5.804 | 0.6921 | 1.070 | 4.53 / 4.46 |
| `OPENAQ_368393` | Rommani Thungsikan Park | ภาคกลางและตะวันตก | 952 | 19.61 | 19.84 | **4.497** | 5.829 | 0.6535 | 0.237 | 4.51 / 4.49 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 50.51 | **36.583** | 65.989 | 0.4581 | -26.835 | 36.32 / 36.84 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.09 | **21.085** | 47.147 | 0.5587 | -7.400 | 21.00 / 21.17 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 41.98 | **18.374** | 33.790 | 0.6529 | -5.086 | 18.18 / 18.58 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 42.81 | **15.855** | 28.116 | 0.7495 | -8.373 | 15.90 / 15.80 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 47.58 | **13.436** | 20.804 | 0.7867 | -4.008 | 13.35 / 13.53 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 31.57 | **13.029** | 15.145 | -0.4189 | 12.300 | 13.05 / 13.01 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 31.65 | **12.894** | 23.870 | 0.4988 | 9.591 | 12.91 / 12.88 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 40.83 | **12.354** | 17.125 | 0.5121 | 11.250 | 12.76 / 11.93 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.42 | **11.661** | 16.619 | 0.4345 | 7.763 | 11.77 / 11.55 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.30 | **11.311** | 20.569 | 0.7227 | 4.689 | 11.32 / 11.30 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 21.73 | **11.213** | 12.295 | -2.1083 | 11.213 | 11.10 / 11.34 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.01 | **10.602** | 17.629 | 0.6583 | -4.629 | 10.71 / 10.50 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.90 | **10.411** | 13.731 | 0.7370 | 7.467 | 10.33 / 10.49 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 909 | 23.46 | 25.49 | **10.228** | 35.600 | 0.0364 | 2.037 | 9.38 / 11.11 |
| `OPENAQ_1993935` | Nong Bua Lamphu Provincial Administrative Organization | ภาคตะวันออกเฉียงเหนือ | 967 | 19.87 | 28.80 | **9.629** | 14.638 | 0.0749 | 8.931 | 9.76 / 9.50 |

## [v2] `ir_pinball` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.489** | Mean Station MAE: **6.459** | Median Station RMSE: **7.345**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.30 | **3.616** | 4.962 | 0.5843 | 0.663 | 3.62 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.16 | **3.963** | 5.378 | 0.6447 | 1.719 | 3.96 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 14.73 | **3.973** | 4.779 | 0.0144 | 2.630 | 3.97 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 23.69 | **4.046** | 5.598 | 0.6261 | 0.119 | 4.05 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 26.01 | **4.086** | 5.716 | 0.8117 | -0.572 | 4.09 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.33 | **4.223** | 5.744 | 0.7074 | -0.175 | 4.22 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.19 | **4.224** | 5.594 | 0.7431 | -1.144 | 4.22 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.83 | **4.279** | 5.617 | 0.6650 | 1.615 | 4.28 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.34 | **4.281** | 5.502 | 0.2911 | 1.756 | 4.28 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 16.83 | **4.310** | 5.818 | 0.0471 | 1.597 | 4.31 / — |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 474 | 22.69 | 24.12 | **4.373** | 6.013 | 0.6446 | 1.434 | 4.37 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.32 | **4.397** | 6.420 | 0.3872 | 1.142 | 4.40 / — |
| `OPENAQ_225631` | National Economic and Social Development Council Office | ภาคกลางและตะวันตก | 490 | 20.25 | 21.62 | **4.420** | 5.771 | 0.7225 | 1.366 | 4.42 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.68 | **4.424** | 5.900 | 0.6197 | 1.275 | 4.42 / — |
| `OPENAQ_225673` | National Housing Authority Dindaeng | ภาคกลางและตะวันตก | 327 | 25.20 | 25.56 | **4.451** | 6.334 | 0.6667 | 0.362 | 4.45 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 50.31 | **35.299** | 65.065 | 0.4737 | -26.925 | 35.30 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 43.31 | **20.047** | 46.382 | 0.5740 | -8.502 | 20.05 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 37.13 | **17.894** | 34.435 | 0.6345 | -9.142 | 17.89 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 47.81 | **16.921** | 29.102 | 0.7316 | -3.415 | 16.92 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 30.91 | **13.631** | 25.222 | 0.4359 | 9.125 | 13.63 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 44.91 | **13.381** | 21.035 | 0.7802 | -6.152 | 13.38 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 28.75 | **12.010** | 20.579 | 0.5353 | -5.998 | 12.01 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 41.19 | **11.961** | 20.974 | 0.7127 | 3.447 | 11.96 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 22.20 | **11.690** | 12.725 | -2.4756 | 11.690 | 11.69 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 30.09 | **11.292** | 16.085 | 0.4681 | 7.458 | 11.29 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.47 | **11.066** | 13.018 | -0.0487 | 10.152 | 11.07 / — |
| `OPENAQ_228541` | 60th Anniversary Queen Sirikit Public Park, Loei | ภาคตะวันออกเฉียงเหนือ | 423 | 26.98 | 35.02 | **10.226** | 15.733 | 0.5177 | 8.039 | 10.23 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.89 | **10.160** | 18.459 | 0.7490 | 1.170 | 10.16 / — |
| `OPENAQ_1993935` | Nong Bua Lamphu Provincial Administrative Organization | ภาคตะวันออกเฉียงเหนือ | 487 | 19.88 | 28.51 | **9.687** | 15.916 | -0.0981 | 8.634 | 9.69 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 20.13 | **9.307** | 10.085 | -4.1561 | 8.919 | 9.31 / — |

## [v2] `ir_pinball` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.560** | Mean Station MAE: **6.561** | Median Station RMSE: **7.444**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.57 | **3.545** | 4.735 | 0.5918 | 1.073 | 3.62 / 3.47 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.84 | **3.695** | 4.916 | 0.6997 | 1.401 | 3.96 / 3.42 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 14.79 | **3.978** | 4.809 | 0.0452 | 2.504 | 3.97 / 4.05 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.25 | **4.076** | 5.462 | 0.6300 | 0.733 | 4.05 / 4.11 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.17 | **4.167** | 5.593 | 0.7441 | -1.192 | 4.22 / 4.11 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.36 | **4.241** | 5.902 | 0.7973 | -1.112 | 4.09 / 4.40 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 18.14 | **4.276** | 5.213 | -0.2330 | 3.683 | 4.90 / 3.65 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.23 | **4.284** | 6.045 | 0.4782 | -1.405 | 4.53 / 4.03 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 21.25 | **4.364** | 5.796 | 0.7024 | -0.256 | 4.22 / 4.51 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.86 | **4.395** | 5.585 | 0.6715 | 1.683 | 4.28 / 4.51 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.46 | **4.407** | 5.752 | 0.6240 | 1.141 | 4.42 / 4.39 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.51 | **4.436** | 5.997 | 0.5348 | -0.443 | 4.46 / 4.41 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 16.29 | **4.437** | 5.585 | 0.2679 | 1.770 | 4.28 / 4.59 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.71 | **4.457** | 5.960 | 0.6476 | 1.146 | 4.37 / 4.54 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 960 | 18.91 | 21.27 | **4.485** | 5.898 | 0.5282 | 2.357 | 4.85 / 4.11 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 49.84 | **37.132** | 68.518 | 0.4157 | -27.502 | 35.30 / 38.97 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 43.91 | **21.282** | 48.004 | 0.5425 | -7.583 | 20.05 / 22.54 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 38.22 | **18.845** | 35.535 | 0.6162 | -8.849 | 17.89 / 19.81 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 46.15 | **17.173** | 30.598 | 0.7033 | -5.035 | 16.92 / 17.43 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.15 | **13.948** | 22.779 | 0.7443 | -5.434 | 13.38 / 14.54 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 30.60 | **13.258** | 24.565 | 0.4691 | 8.536 | 13.63 / 12.88 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 40.22 | **12.332** | 21.485 | 0.6974 | 2.610 | 11.96 / 12.71 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.36 | **12.041** | 21.005 | 0.5148 | -6.281 | 12.01 / 12.07 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 22.54 | **12.026** | 13.124 | -2.5422 | 12.026 | 11.69 / 12.40 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.31 | **11.837** | 14.009 | -0.2141 | 11.043 | 11.07 / 12.62 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.81 | **11.393** | 16.067 | 0.4715 | 7.150 | 11.29 / 11.50 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.55 | **11.114** | 13.391 | -1.0617 | 10.573 | 9.30 / 12.95 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.78 | **10.394** | 11.671 | -1.5808 | 10.045 | 10.35 / 10.45 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 28.23 | **10.253** | 19.159 | 0.7402 | -0.031 | 10.16 / 10.35 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.12 | **9.961** | 12.903 | -0.5310 | -9.173 | 11.21 / 8.71 |

## [v2] `ir_pinball` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.618** | Mean Station MAE: **6.642** | Median Station RMSE: **7.331**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.50 | **3.421** | 4.393 | 0.7572 | 1.075 | — / 3.42 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.85 | **3.472** | 4.489 | 0.6006 | 1.496 | — / 3.47 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.45 | **3.649** | 4.518 | 0.0543 | 2.980 | — / 3.65 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.76 | **4.028** | 5.707 | 0.5306 | -0.938 | — / 4.03 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.83 | **4.107** | 5.316 | 0.6344 | 1.378 | — / 4.11 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 22.14 | **4.109** | 5.592 | 0.7451 | -1.240 | — / 4.11 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 20.51 | **4.110** | 5.433 | 0.5759 | 1.624 | — / 4.11 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 18.24 | **4.389** | 5.598 | 0.6286 | 1.005 | — / 4.39 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 24.70 | **4.400** | 6.087 | 0.7824 | -1.661 | — / 4.40 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.54 | **4.411** | 5.818 | 0.5600 | -0.349 | — / 4.41 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.40 | **4.431** | 5.761 | 0.6928 | 1.923 | — / 4.43 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 460 | 22.21 | 22.74 | **4.482** | 5.891 | 0.6796 | 0.527 | — / 4.48 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 20.51 | **4.490** | 5.964 | 0.7015 | -0.088 | — / 4.49 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 22.50 | **4.506** | 5.968 | 0.7590 | -1.228 | — / 4.51 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 21.16 | **4.506** | 5.848 | 0.6973 | -0.337 | — / 4.51 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 49.38 | **38.966** | 71.805 | 0.3576 | -28.078 | — / 38.97 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 44.52 | **22.543** | 49.606 | 0.5101 | -6.644 | — / 22.54 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 39.33 | **19.814** | 36.621 | 0.5979 | -8.551 | — / 19.81 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 44.47 | **17.427** | 32.035 | 0.6748 | -6.667 | — / 17.43 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 47.43 | **14.539** | 24.463 | 0.7073 | -4.687 | — / 14.54 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 42.46 | **12.948** | 15.353 | -1.6894 | 12.663 | — / 12.95 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 30.27 | **12.877** | 23.876 | 0.5025 | 7.934 | — / 12.88 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 39.23 | **12.709** | 21.992 | 0.6817 | 1.760 | — / 12.71 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 31.17 | **12.620** | 14.949 | -0.3817 | 11.946 | — / 12.62 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 22.92 | **12.397** | 13.553 | -2.6096 | 12.397 | — / 12.40 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 27.97 | **12.072** | 21.418 | 0.4944 | -6.561 | — / 12.07 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.52 | **11.497** | 16.048 | 0.4750 | 6.833 | — / 11.50 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 44.79 | **10.982** | 14.638 | 0.6986 | 8.383 | — / 10.98 |
| `OPENAQ_225692` | Health Promotion Hospital Sob Pad, Lampang | ภาคเหนือ | 136 | 39.95 | 45.47 | **10.919** | 15.153 | 0.7256 | 5.527 | — / 10.92 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.53 | **10.709** | 14.816 | 0.7667 | 6.986 | — / 10.71 |

## [v2] `ir_pinball` | `single24h` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.508** | Mean Station MAE: **6.402** | Median Station RMSE: **7.399**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 14.74 | **2.353** | 3.066 | 0.5734 | 0.287 | 2.36 / 2.35 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 15.56 | **3.376** | 4.534 | 0.6258 | 0.057 | 3.37 / 3.38 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.78 | **3.523** | 4.557 | 0.7419 | 1.349 | 3.54 / 3.50 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 23.35 | **4.002** | 5.327 | 0.6481 | -0.168 | 4.07 / 3.93 |
| `OPENAQ_225574` | Phra Kanong District Office,  Bangkok | ภาคกลางและตะวันตก | 891 | 20.74 | 22.37 | **4.022** | 5.398 | 0.7328 | 1.634 | 4.05 / 3.99 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 22.08 | **4.122** | 5.596 | 0.7439 | -1.281 | 4.15 / 4.10 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.00 | **4.153** | 5.361 | 0.6733 | 0.682 | 4.17 / 4.13 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.36 | **4.198** | 6.070 | 0.7857 | -1.119 | 4.24 / 4.15 |
| `OPENAQ_225602` | Municipal Waste Water Pumping Station | ภาคตะวันออกเฉียงเหนือ | 944 | 23.10 | 22.96 | **4.218** | 6.021 | 0.7060 | -0.142 | 4.28 / 4.16 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.33 | **4.250** | 5.823 | 0.5614 | -0.615 | 4.25 / 4.25 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.69 | **4.267** | 6.129 | 0.4635 | 0.051 | 4.29 / 4.25 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.40 | **4.271** | 5.467 | 0.6852 | 1.219 | 4.26 / 4.28 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 19.15 | **4.297** | 5.672 | 0.6507 | 0.948 | 4.26 / 4.34 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.13 | **4.306** | 5.668 | 0.6813 | 0.569 | 4.26 / 4.36 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 23.72 | **4.354** | 5.761 | 0.6966 | 1.183 | 4.41 / 4.29 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 51.51 | **33.657** | 62.779 | 0.5095 | -25.838 | 33.33 / 33.99 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 45.13 | **18.547** | 42.632 | 0.6392 | -6.357 | 18.57 / 18.52 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 41.70 | **17.792** | 32.458 | 0.6798 | -5.370 | 17.70 / 17.88 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 47.01 | **15.265** | 26.264 | 0.7814 | -4.173 | 15.29 / 15.24 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 32.49 | **13.087** | 24.674 | 0.4644 | 10.434 | 13.07 / 13.10 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 31.60 | **12.709** | 17.881 | 0.3454 | 8.943 | 12.75 / 12.67 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.74 | **12.561** | 20.054 | 0.8018 | -4.845 | 12.52 / 12.60 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 31.08 | **12.460** | 14.612 | -0.3207 | 11.807 | 12.59 / 12.33 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 28.34 | **11.961** | 20.856 | 0.5217 | -6.296 | 12.16 / 11.76 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 40.42 | **11.738** | 16.628 | 0.5400 | 10.846 | 12.08 / 11.37 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 118 | 10.51 | 21.83 | **11.319** | 12.548 | -2.2376 | 11.319 | 11.25 / 11.40 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.52 | **10.775** | 19.729 | 0.7449 | 4.914 | 10.73 / 10.82 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.49 | **10.751** | 11.636 | -1.5655 | 10.751 | 10.56 / 10.95 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 44.01 | **10.381** | 14.169 | 0.7200 | 7.577 | 10.25 / 10.51 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 39.80 | **10.369** | 12.009 | -0.6581 | 9.820 | 10.43 / 10.31 |

## [v2] `lag_gbdt` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.925** | Mean Station MAE: **6.487** | Median Station RMSE: **7.616**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.54 | **2.839** | 3.878 | 0.8153 | 1.102 | 2.84 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.48 | **3.487** | 4.620 | 0.6396 | 1.832 | 3.49 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 19.73 | **3.751** | 5.244 | 0.6461 | 1.731 | 3.75 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.08 | **3.840** | 5.566 | 0.5613 | -0.496 | 3.84 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 25.34 | **3.978** | 5.780 | 0.6013 | 1.771 | 3.98 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 25.31 | **4.017** | 5.681 | 0.6033 | 0.851 | 4.02 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 23.20 | **4.126** | 5.659 | 0.7160 | 1.695 | 4.13 / — |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 490 | 22.12 | 23.36 | **4.224** | 5.872 | 0.7303 | 1.247 | 4.22 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 18.10 | **4.234** | 5.109 | -0.1607 | 3.649 | 4.23 / — |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 473 | 25.20 | 25.99 | **4.255** | 5.853 | 0.7074 | 0.795 | 4.25 / — |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 472 | 24.12 | 25.98 | **4.280** | 5.606 | 0.7812 | 1.864 | 4.28 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 22.51 | **4.290** | 5.419 | 0.6977 | 2.926 | 4.29 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 20.45 | **4.301** | 5.872 | 0.6232 | 3.046 | 4.30 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 17.24 | **4.308** | 5.297 | 0.2103 | 2.012 | 4.31 / — |
| `OPENAQ_368402` | Serithai Park | ภาคกลางและตะวันตก | 474 | 23.57 | 26.02 | **4.344** | 6.013 | 0.6719 | 2.451 | 4.34 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 65.83 | **24.043** | 42.478 | 0.7757 | -11.406 | 24.04 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 50.90 | **17.904** | 36.174 | 0.7409 | -0.919 | 17.90 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 36.95 | **16.374** | 29.310 | 0.2382 | 15.156 | 16.37 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 42.76 | **16.183** | 29.210 | 0.7370 | -3.509 | 16.18 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 49.73 | **13.440** | 19.610 | 0.8090 | -1.330 | 13.44 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 48.60 | **13.114** | 20.564 | 0.7238 | 10.859 | 13.11 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 32.97 | **13.074** | 18.096 | 0.3267 | 10.336 | 13.07 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 41.02 | **12.447** | 18.175 | 0.4422 | 11.708 | 12.45 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 48.47 | **12.229** | 20.369 | 0.8685 | -2.759 | 12.23 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 41.86 | **11.798** | 13.126 | -0.9977 | 11.700 | 11.80 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 46.40 | **11.546** | 15.763 | 0.6562 | 9.935 | 11.55 / — |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 469 | 22.74 | 31.43 | **10.496** | 17.210 | 0.2826 | 8.696 | 10.50 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 20.80 | **10.293** | 11.396 | -1.7877 | 10.293 | 10.29 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 31.61 | **10.070** | 16.025 | 0.7182 | -3.138 | 10.07 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 30.19 | **9.842** | 15.953 | 0.8125 | 2.476 | 9.84 / — |

## [v2] `lag_gbdt` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.961** | Mean Station MAE: **6.588** | Median Station RMSE: **7.670**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.75 | **3.007** | 4.060 | 0.7952 | 1.320 | 2.84 / 3.18 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.34 | **3.471** | 4.587 | 0.6170 | 1.837 | 3.49 / 3.45 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.16 | **3.869** | 5.591 | 0.5536 | -0.471 | 3.84 / 3.90 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 25.01 | **3.959** | 5.556 | 0.6133 | 0.647 | 4.02 / 3.90 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.66 | **4.045** | 5.761 | 0.5884 | 2.147 | 3.98 / 4.12 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 20.18 | **4.047** | 5.447 | 0.6162 | 2.228 | 3.75 / 4.35 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 22.09 | **4.115** | 5.220 | 0.7194 | 2.500 | 4.29 / 3.94 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 23.17 | **4.161** | 5.620 | 0.7202 | 1.669 | 4.13 / 4.20 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 397 | 15.26 | 17.11 | **4.213** | 5.132 | 0.2606 | 1.853 | 4.31 / 4.11 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 20.26 | **4.221** | 5.704 | 0.6302 | 2.935 | 4.30 / 4.14 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 929 | 24.13 | 25.98 | **4.251** | 5.512 | 0.7887 | 1.855 | 4.28 / 4.22 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 935 | 25.20 | 25.94 | **4.257** | 5.763 | 0.7136 | 0.741 | 4.25 / 4.26 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 978 | 22.22 | 23.53 | **4.267** | 5.896 | 0.7311 | 1.314 | 4.22 / 4.31 |
| `OPENAQ_225653` | Chokchai Police Station | ภาคกลางและตะวันตก | 930 | 22.46 | 25.30 | **4.408** | 6.132 | 0.6495 | 2.831 | 4.35 / 4.47 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 25.44 | **4.447** | 5.968 | 0.7580 | 1.740 | 4.38 / 4.51 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 65.04 | **25.460** | 45.181 | 0.7459 | -12.310 | 24.04 / 26.88 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 50.02 | **18.446** | 37.919 | 0.7145 | -1.477 | 17.90 / 19.00 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 42.95 | **16.378** | 29.634 | 0.7331 | -4.124 | 16.18 / 16.58 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 36.25 | **15.530** | 28.259 | 0.2975 | 14.188 | 16.37 / 14.67 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 49.66 | **13.513** | 20.091 | 0.8011 | -1.927 | 13.44 / 13.59 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 32.95 | **12.888** | 17.859 | 0.3470 | 10.296 | 13.07 / 12.70 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 47.28 | **12.491** | 19.639 | 0.7472 | 9.676 | 13.11 / 11.86 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 41.32 | **12.343** | 17.779 | 0.4741 | 11.740 | 12.45 / 12.23 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 47.99 | **12.297** | 20.808 | 0.8628 | -3.187 | 12.23 / 12.37 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 41.38 | **11.472** | 12.990 | -0.9401 | 11.403 | 11.80 / 11.14 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 46.19 | **11.418** | 15.568 | 0.6620 | 9.752 | 11.55 / 11.29 |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 936 | 22.80 | 31.23 | **10.217** | 16.681 | 0.3287 | 8.436 | 10.50 / 9.94 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 31.63 | **10.060** | 15.840 | 0.7241 | -3.009 | 10.07 / 10.05 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 94 | 29.63 | 39.12 | **10.038** | 11.172 | -0.6901 | 9.494 | 9.51 / 10.62 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.04 | **9.848** | 12.057 | 0.1007 | 8.767 | 9.75 / 9.95 |

## [v2] `lag_gbdt` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **6.004** | Mean Station MAE: **6.678** | Median Station RMSE: **7.778**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.97 | **3.179** | 4.238 | 0.7741 | 1.543 | — / 3.18 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.20 | **3.454** | 4.553 | 0.5892 | 1.841 | — / 3.45 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 24.71 | **3.899** | 5.426 | 0.6239 | 0.438 | — / 3.90 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.26 | **3.899** | 5.616 | 0.5454 | -0.446 | — / 3.90 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 21.65 | **3.936** | 5.007 | 0.7417 | 2.065 | — / 3.94 |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 194 | 15.28 | 16.97 | **4.113** | 4.954 | 0.3129 | 1.687 | — / 4.11 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 26.00 | **4.116** | 5.741 | 0.5737 | 2.542 | — / 4.12 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 20.06 | **4.140** | 5.529 | 0.6378 | 2.823 | — / 4.14 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 23.14 | **4.196** | 5.579 | 0.7245 | 1.643 | — / 4.20 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 25.99 | **4.221** | 5.413 | 0.7964 | 1.845 | — / 4.22 |
| `OPENAQ_225571` | Bang Khun Thian District Office, Bangkok | ภาคกลางและตะวันตก | 462 | 25.20 | 25.89 | **4.259** | 5.669 | 0.7200 | 0.685 | — / 4.26 |
| `OPENAQ_225591` | Ladphrao District Office, Bangkok | ภาคกลางและตะวันตก | 488 | 22.32 | 23.70 | **4.310** | 5.920 | 0.7318 | 1.380 | — / 4.31 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 20.62 | **4.347** | 5.646 | 0.5855 | 2.733 | — / 4.35 |
| `OPENAQ_225573` | Hat Yai Municipality | ภาคใต้ | 54 | 19.07 | 18.98 | **4.445** | 8.505 | -0.0918 | -0.090 | — / 4.45 |
| `OPENAQ_225660` | Chaloem Phrakiat Rama 9 Park Min buri, Bangkok | ภาคกลางและตะวันตก | 487 | 24.95 | 26.41 | **4.461** | 6.315 | 0.7071 | 1.468 | — / 4.46 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 64.24 | **26.877** | 47.732 | 0.7161 | -13.215 | — / 26.88 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 49.12 | **19.000** | 39.621 | 0.6875 | -2.046 | — / 19.00 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 43.13 | **16.576** | 30.059 | 0.7291 | -4.750 | — / 16.58 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 35.54 | **14.668** | 27.144 | 0.3570 | 13.200 | — / 14.67 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 49.57 | **13.588** | 20.580 | 0.7929 | -2.550 | — / 13.59 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 32.94 | **12.696** | 17.612 | 0.3677 | 10.255 | — / 12.70 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 47.51 | **12.366** | 21.242 | 0.8570 | -3.618 | — / 12.37 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 41.64 | **12.234** | 17.352 | 0.5065 | 11.775 | — / 12.23 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 45.94 | **11.860** | 18.655 | 0.7710 | 8.476 | — / 11.86 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 45.97 | **11.288** | 15.366 | 0.6679 | 9.565 | — / 11.29 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 40.90 | **11.142** | 12.850 | -0.8842 | 11.102 | — / 11.14 |
| `OPENAQ_418809` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 45 | 29.43 | 39.47 | **10.619** | 11.379 | -0.7058 | 10.041 | — / 10.62 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 51.66 | **10.427** | 13.493 | 0.8065 | 9.109 | — / 10.43 |
| `OPENAQ_225609` | Nakhonsawan Irrigation Project | ภาคกลางและตะวันตก | 132 | 34.16 | 40.45 | **10.250** | 12.912 | 0.4574 | 6.296 | — / 10.25 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 31.65 | **10.050** | 15.654 | 0.7299 | -2.881 | — / 10.05 |

## [v2] `ssm_gru_vsn` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.421** | Mean Station MAE: **6.452** | Median Station RMSE: **7.367**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 15.11 | **2.934** | 3.860 | 0.3374 | 0.666 | 2.93 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 15.93 | **3.417** | 4.746 | 0.7233 | 0.490 | 3.42 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 15.90 | **3.561** | 5.030 | 0.5728 | 0.260 | 3.56 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.51 | **3.874** | 5.704 | 0.5162 | 1.334 | 3.87 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.97 | **3.913** | 5.472 | 0.6428 | 1.398 | 3.91 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.93 | **4.030** | 5.440 | 0.7570 | -0.402 | 4.03 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 16.86 | **4.054** | 5.041 | 0.4049 | 2.276 | 4.05 / — |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 472 | 18.24 | 19.69 | **4.061** | 5.520 | 0.6690 | 1.455 | 4.06 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 18.46 | **4.086** | 5.539 | 0.6051 | 0.452 | 4.09 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 20.03 | **4.105** | 5.197 | 0.7132 | 1.814 | 4.11 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 24.19 | **4.135** | 5.797 | 0.5869 | -0.272 | 4.13 / — |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 470 | 19.58 | 21.74 | **4.181** | 5.413 | 0.6984 | 2.156 | 4.18 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.92 | **4.196** | 5.676 | 0.6480 | 1.515 | 4.20 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.49 | **4.196** | 5.469 | 0.7347 | -0.019 | 4.20 / — |
| `OPENAQ_368407` | Wacchirabenchatat Park | ภาคกลางและตะวันตก | 381 | 14.98 | 17.17 | **4.202** | 5.245 | 0.5546 | 2.192 | 4.20 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 55.63 | **34.394** | 61.322 | 0.5325 | -21.609 | 34.39 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 45.60 | **19.587** | 44.301 | 0.6114 | -6.217 | 19.59 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 40.97 | **17.015** | 32.103 | 0.6823 | -5.306 | 17.02 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 45.84 | **16.220** | 28.125 | 0.7493 | -5.386 | 16.22 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 33.02 | **13.861** | 24.825 | 0.4535 | 11.226 | 13.86 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 46.74 | **13.345** | 21.693 | 0.7663 | -4.321 | 13.35 / — |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 81 | 30.16 | 43.12 | **13.260** | 16.220 | -2.0504 | 12.965 | 13.26 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 40.99 | **13.174** | 19.949 | 0.3281 | 11.682 | 13.17 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.97 | **12.019** | 17.029 | 0.4038 | 6.332 | 12.02 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 45.75 | **11.956** | 15.688 | 0.6595 | 9.292 | 11.96 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.51 | **11.952** | 14.216 | -0.2506 | 11.198 | 11.95 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.55 | **11.599** | 19.445 | 0.5851 | -5.199 | 11.60 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 40.82 | **11.398** | 19.976 | 0.7394 | 3.075 | 11.40 / — |
| `OPENAQ_6326620` | At Nong Lu Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 59 | 20.14 | 27.22 | **10.525** | 14.726 | -0.1252 | 7.086 | 10.53 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 28.22 | **10.471** | 19.197 | 0.7285 | 0.501 | 10.47 / — |

## [v2] `ssm_gru_vsn` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.623** | Mean Station MAE: **6.546** | Median Station RMSE: **7.482**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 15.87 | **3.320** | 4.400 | 0.1217 | 1.411 | 2.93 / 3.71 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.39 | **3.343** | 4.580 | 0.7394 | 0.952 | 3.42 / 3.27 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 16.03 | **3.606** | 4.942 | 0.5554 | 0.524 | 3.56 / 3.65 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.23 | **4.078** | 5.335 | 0.7671 | -0.128 | 4.03 / 4.13 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 25.19 | **4.087** | 5.483 | 0.6271 | 1.675 | 3.91 / 4.27 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 24.10 | **4.161** | 5.715 | 0.5909 | -0.267 | 4.13 / 4.19 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 17.08 | **4.207** | 5.164 | 0.3743 | 2.566 | 4.05 / 4.36 |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 831 | 18.14 | 20.29 | **4.261** | 5.908 | 0.4801 | 2.151 | 3.87 / 4.67 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 20.54 | **4.291** | 5.442 | 0.6882 | 2.361 | 4.11 / 4.48 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 19.31 | **4.301** | 5.600 | 0.5943 | 1.358 | 4.09 / 4.52 |
| `OPENAQ_368485` | Benchasiri Park | ภาคกลางและตะวันตก | 943 | 18.20 | 20.09 | **4.311** | 5.664 | 0.6517 | 1.884 | 4.06 / 4.56 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 24.00 | **4.335** | 5.687 | 0.7803 | 0.292 | 4.26 / 4.41 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.09 | **4.361** | 5.743 | 0.6985 | 1.556 | 4.23 / 4.50 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 930 | 19.59 | 21.99 | **4.367** | 5.627 | 0.6739 | 2.404 | 4.18 / 4.56 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.83 | **4.384** | 5.720 | 0.6281 | 1.511 | 4.20 / 4.57 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 59.95 | **31.593** | 55.616 | 0.6150 | -17.401 | 34.39 / 28.79 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 46.01 | **19.309** | 43.400 | 0.6260 | -5.487 | 19.59 / 19.02 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 41.18 | **17.395** | 32.492 | 0.6791 | -5.892 | 17.02 / 17.78 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 47.12 | **15.453** | 26.043 | 0.7851 | -4.062 | 16.22 / 14.68 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 46.78 | **13.908** | 22.531 | 0.7498 | -4.799 | 13.35 / 14.49 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.48 | **13.710** | 25.619 | 0.4226 | 11.414 | 13.86 / 13.55 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.27 | **12.455** | 17.552 | 0.3693 | 7.611 | 12.02 / 12.90 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 40.58 | **12.395** | 18.692 | 0.4187 | 11.000 | 13.17 / 11.57 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.14 | **11.734** | 14.224 | -0.2515 | 10.872 | 11.95 / 11.51 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 36.99 | **11.675** | 12.814 | -2.1109 | 11.255 | 10.59 / 12.82 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 45.15 | **11.539** | 15.060 | 0.6836 | 8.717 | 11.96 / 11.11 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 41.19 | **11.403** | 19.744 | 0.7445 | 3.586 | 11.40 / 11.41 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.74 | **11.156** | 18.400 | 0.6277 | -3.899 | 11.60 / 10.72 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 161 | 29.98 | 40.19 | **10.667** | 13.581 | -1.1208 | 10.209 | 13.26 / 8.04 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 29.39 | **10.158** | 17.878 | 0.7738 | 1.136 | 10.47 / 9.84 |

## [v2] `ssm_gru_vsn` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.760** | Mean Station MAE: **6.578** | Median Station RMSE: **7.581**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 16.85 | **3.266** | 4.403 | 0.7561 | 1.425 | — / 3.27 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 16.15 | **3.652** | 4.850 | 0.5339 | 0.797 | — / 3.65 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 16.62 | **3.705** | 4.880 | -0.1031 | 2.155 | — / 3.71 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.53 | **4.126** | 5.228 | 0.7773 | 0.148 | — / 4.13 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 24.01 | **4.187** | 5.629 | 0.5951 | -0.261 | — / 4.19 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 26.03 | **4.236** | 5.872 | 0.7975 | -0.332 | — / 4.24 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 25.42 | **4.270** | 5.496 | 0.6093 | 1.966 | — / 4.27 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 17.32 | **4.363** | 5.286 | 0.3428 | 2.863 | — / 4.36 |
| `OPENAQ_225624` | Odeon Circus | ภาคกลางและตะวันตก | 441 | 25.75 | 24.54 | **4.408** | 5.979 | 0.6709 | -1.204 | — / 4.41 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 24.41 | **4.410** | 5.732 | 0.7777 | 0.686 | — / 4.41 |
| `OPENAQ_368394` | Lumpini park | ภาคกลางและตะวันตก | 318 | 16.35 | 19.53 | **4.421** | 5.706 | 0.5186 | 3.182 | — / 4.42 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.92 | **4.467** | 5.994 | 0.7998 | 1.804 | — / 4.47 |
| `OPENAQ_225582` | Khlong Toei District Office, Bangkok | ภาคกลางและตะวันตก | 447 | 24.10 | 25.35 | **4.468** | 6.024 | 0.7066 | 1.243 | — / 4.47 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 21.07 | **4.482** | 5.681 | 0.6630 | 2.921 | — / 4.48 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 24.84 | **4.497** | 5.765 | 0.6923 | 2.357 | — / 4.50 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 64.27 | **28.791** | 49.253 | 0.6977 | -13.193 | — / 28.79 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 46.42 | **19.025** | 42.460 | 0.6411 | -4.742 | — / 19.02 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 41.40 | **17.783** | 32.883 | 0.6758 | -6.489 | — / 17.78 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 48.40 | **14.682** | 23.764 | 0.8210 | -2.730 | — / 14.68 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 46.83 | **14.495** | 23.372 | 0.7328 | -5.296 | — / 14.49 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 33.94 | **13.555** | 26.405 | 0.3915 | 11.606 | — / 13.55 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 31.61 | **12.903** | 18.074 | 0.3340 | 8.925 | — / 12.90 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 275 | 29.86 | 40.14 | **11.574** | 17.268 | 0.5113 | 10.280 | — / 11.57 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 29.77 | **11.513** | 14.232 | -0.2524 | 10.541 | — / 11.51 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 41.57 | **11.408** | 19.505 | 0.7496 | 4.104 | — / 11.41 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 44.54 | **11.113** | 14.391 | 0.7087 | 8.130 | — / 11.11 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 31.92 | **10.717** | 17.302 | 0.6701 | -2.610 | — / 10.72 |
| `OPENAQ_225661` | Nong Thin Public Park, Nong Khai | ภาคตะวันออกเฉียงเหนือ | 465 | 29.31 | 33.25 | **10.565** | 17.931 | 0.2864 | 3.935 | — / 10.56 |
| `OPENAQ_225569` | Health Promotion Hospital Bankhaohin | ภาคตะวันออก | 445 | 24.55 | 24.56 | **10.496** | 40.624 | 0.0304 | 0.006 | — / 10.50 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 49.82 | **10.139** | 13.933 | 0.7937 | 7.272 | — / 10.14 |

## [v2] `st_sat_gnn` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.415** | Mean Station MAE: **6.276** | Median Station RMSE: **7.238**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 16.30 | **3.085** | 3.929 | 0.3136 | 1.850 | 3.08 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 16.72 | **3.728** | 5.239 | 0.5366 | 1.075 | 3.73 / — |
| `OPENAQ_1299596` | Phangnga Provincial Government Center | ภาคใต้ | 203 | 15.23 | 15.92 | **3.799** | 5.255 | 0.2228 | 0.693 | 3.80 / — |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 17.45 | **3.850** | 5.159 | 0.6730 | 2.005 | 3.85 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 15.26 | **4.058** | 5.176 | 0.3726 | 0.676 | 4.06 / — |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 423 | 14.81 | 16.75 | **4.113** | 5.592 | 0.4043 | 1.946 | 4.11 / — |
| `OPENAQ_225673` | National Housing Authority Dindaeng | ภาคกลางและตะวันตก | 327 | 25.20 | 25.67 | **4.237** | 6.057 | 0.6953 | 0.470 | 4.24 / — |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 290 | 12.10 | 15.06 | **4.276** | 5.086 | -0.1165 | 2.960 | 4.28 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.12 | **4.280** | 6.288 | 0.4400 | -0.458 | 4.28 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 23.05 | **4.282** | 5.715 | 0.7318 | -0.290 | 4.28 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 14.75 | **4.342** | 5.135 | -0.3697 | 3.630 | 4.34 / — |
| `OPENAQ_225580` | National Housing Authority Klongchan | ภาคกลางและตะวันตก | 427 | 18.18 | 19.61 | **4.389** | 6.120 | 0.4431 | 1.434 | 4.39 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.04 | **4.395** | 5.989 | 0.5383 | -0.961 | 4.39 / — |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 475 | 17.41 | 18.77 | **4.411** | 5.727 | 0.6417 | 1.360 | 4.41 / — |
| `OPENAQ_225657` | child development centers, Betong | ภาคใต้ | 477 | 11.02 | 14.23 | **4.424** | 5.513 | -0.4486 | 3.213 | 4.42 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 60.92 | **26.711** | 46.690 | 0.7290 | -16.316 | 26.71 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 43.92 | **18.461** | 31.176 | 0.7004 | -2.349 | 18.46 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 52.84 | **17.418** | 35.309 | 0.7531 | 1.024 | 17.42 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 35.72 | **15.218** | 28.774 | 0.2658 | 13.932 | 15.22 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 44.78 | **13.229** | 21.863 | 0.6879 | 7.038 | 13.23 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 30.46 | **12.117** | 14.316 | -0.2683 | 11.144 | 12.12 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 29.63 | **11.849** | 16.940 | 0.4100 | 6.999 | 11.85 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 50.32 | **11.569** | 19.345 | 0.8814 | -0.909 | 11.57 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 51.91 | **11.372** | 16.576 | 0.8635 | 0.848 | 11.37 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.65 | **11.154** | 18.597 | 0.6205 | -5.095 | 11.15 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 45.15 | **10.972** | 15.002 | 0.6886 | 8.691 | 10.97 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 37.86 | **10.526** | 15.871 | 0.5747 | 8.556 | 10.53 / — |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 62 | 10.51 | 20.32 | **9.817** | 10.965 | -1.5808 | 9.817 | 9.82 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 29.70 | **9.728** | 16.756 | 0.7931 | 1.988 | 9.73 / — |
| `OPENAQ_225579` | Yupparaj Wittayalai School | ภาคเหนือ | 469 | 22.74 | 29.76 | **9.504** | 17.209 | 0.2827 | 7.018 | 9.50 / — |

## [v2] `st_sat_gnn` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.510** | Mean Station MAE: **6.402** | Median Station RMSE: **7.349**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.06 | **3.555** | 4.453 | 0.1001 | 2.603 | 3.08 / 4.03 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.10 | **3.707** | 5.150 | 0.5173 | 1.598 | 3.73 / 3.69 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 17.52 | **3.828** | 5.019 | 0.6869 | 2.084 | 3.85 / 3.81 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 15.75 | **4.149** | 5.339 | 0.3310 | 1.232 | 4.06 / 4.24 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 16.92 | **4.201** | 6.055 | 0.4764 | -0.712 | 4.28 / 4.12 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.53 | **4.222** | 5.719 | 0.5944 | 1.014 | 4.48 / 3.95 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 23.35 | **4.264** | 5.761 | 0.7285 | -0.011 | 4.28 / 4.25 |
| `OPENAQ_225605` | Municipal Health Center | ภาคใต้ | 309 | 12.29 | 15.12 | **4.273** | 5.106 | -0.0765 | 2.834 | 4.28 / 4.23 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 945 | 17.32 | 18.37 | **4.281** | 5.568 | 0.6476 | 1.044 | 4.41 / 4.15 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.35 | **4.299** | 5.880 | 0.5528 | -0.602 | 4.39 / 4.20 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 939 | 22.54 | 24.15 | **4.305** | 5.835 | 0.6887 | 1.614 | 4.56 / 4.05 |
| `OPENAQ_225673` | National Housing Authority Dindaeng | ภาคกลางและตะวันตก | 362 | 25.82 | 26.30 | **4.369** | 6.210 | 0.6997 | 0.479 | 4.24 / 5.61 |
| `OPENAQ_353740` | Chanthaburi Meteorological Station | ภาคตะวันออก | 803 | 14.96 | 17.48 | **4.427** | 5.976 | 0.3046 | 2.525 | 4.11 / 4.78 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.70 | **4.430** | 5.877 | 0.7653 | 0.000 | 4.57 / 4.29 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.92 | **4.439** | 5.600 | 0.6698 | 1.738 | 4.45 / 4.42 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 62.79 | **27.104** | 47.644 | 0.7175 | -14.553 | 26.71 / 27.50 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 53.62 | **18.821** | 37.459 | 0.7214 | 2.123 | 17.42 / 20.25 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 44.67 | **18.428** | 31.302 | 0.7022 | -2.402 | 18.46 / 18.39 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 36.61 | **16.081** | 30.468 | 0.1834 | 14.545 | 15.22 / 16.96 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 45.46 | **13.346** | 22.318 | 0.6735 | 7.855 | 13.23 / 13.46 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 52.28 | **12.700** | 21.106 | 0.8588 | 1.102 | 11.57 / 13.84 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 52.15 | **12.222** | 17.738 | 0.8449 | 0.570 | 11.37 / 13.11 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 46.43 | **12.061** | 16.415 | 0.6242 | 9.996 | 10.97 / 13.17 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 30.44 | **12.035** | 14.438 | -0.2895 | 11.169 | 12.12 / 11.95 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 30.68 | **11.947** | 17.171 | 0.3964 | 8.026 | 11.85 / 12.05 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 29.46 | **11.172** | 18.728 | 0.6143 | -5.175 | 11.15 / 11.19 |
| `OPENAQ_228541` | 60th Anniversary Queen Sirikit Public Park, Loei | ภาคตะวันออกเฉียงเหนือ | 846 | 26.76 | 35.14 | **10.671** | 16.132 | 0.4888 | 8.386 | 9.50 / 11.84 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 12.57 | **10.281** | 13.153 | -0.5910 | -9.716 | 10.84 / 9.72 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 37.72 | **10.242** | 15.759 | 0.5868 | 8.141 | 10.53 / 9.94 |
| `OPENAQ_6191210` | hung Thale Luang Station | ภาคเหนือ | 41 | 25.74 | 35.65 | **10.093** | 11.279 | -1.4105 | 9.912 | 8.75 / 11.50 |

## [v2] `st_sat_gnn` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.591** | Mean Station MAE: **6.536** | Median Station RMSE: **7.482**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.49 | **3.686** | 5.056 | 0.4935 | 2.137 | — / 3.69 |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 17.59 | **3.806** | 4.872 | 0.7015 | 2.165 | — / 3.81 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 24.17 | **3.953** | 5.342 | 0.6309 | 0.715 | — / 3.95 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 17.82 | **4.025** | 4.922 | -0.1224 | 3.357 | — / 4.03 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 23.73 | **4.047** | 5.472 | 0.7228 | 1.253 | — / 4.05 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 16.72 | **4.118** | 5.802 | 0.5149 | -0.978 | — / 4.12 |
| `OPENAQ_225637` | South Bangkok Power Plant | ภาคกลางและตะวันตก | 470 | 17.24 | 17.96 | **4.149** | 5.403 | 0.6540 | 0.725 | — / 4.15 |
| `OPENAQ_225636` | Khao Noi Fire Station | ภาคกลางและตะวันตก | 444 | 20.60 | 21.43 | **4.182** | 5.915 | 0.7064 | 0.837 | — / 4.18 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.66 | **4.202** | 5.767 | 0.5676 | -0.237 | — / 4.20 |
| `OPENAQ_225642` | Bang Phlat District Office, Bangkok | ภาคกลางและตะวันตก | 457 | 24.14 | 24.64 | **4.218** | 5.337 | 0.8021 | 0.500 | — / 4.22 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 351 | 14.45 | 16.25 | **4.241** | 5.501 | 0.2882 | 1.802 | — / 4.24 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 23.65 | **4.246** | 5.807 | 0.7252 | 0.270 | — / 4.25 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 484 | 23.73 | 23.21 | **4.291** | 5.782 | 0.7737 | -0.520 | — / 4.29 |
| `OPENAQ_2375` | Bodindecha Sing Singhaseni School | ภาคกลางและตะวันตก | 476 | 18.89 | 21.54 | **4.347** | 5.781 | 0.5198 | 2.652 | — / 4.35 |
| `OPENAQ_225651` | Saphan Sung District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 19.69 | 21.17 | **4.364** | 5.800 | 0.6927 | 1.480 | — / 4.36 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 64.67 | **27.497** | 48.579 | 0.7060 | -12.791 | — / 27.50 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 54.41 | **20.254** | 39.533 | 0.6888 | 3.244 | — / 20.25 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 45.43 | **18.394** | 31.431 | 0.7038 | -2.457 | — / 18.39 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 37.51 | **16.962** | 32.106 | 0.1004 | 15.171 | — / 16.96 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 54.26 | **13.837** | 22.741 | 0.8361 | 3.128 | — / 13.84 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 46.15 | **13.465** | 22.770 | 0.6588 | 8.682 | — / 13.46 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 280 | 36.41 | 47.73 | **13.174** | 17.743 | 0.5573 | 11.328 | — / 13.17 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 52.40 | **13.106** | 18.872 | 0.8258 | 0.281 | — / 13.11 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 31.77 | **12.048** | 17.405 | 0.3825 | 9.081 | — / 12.05 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 30.42 | **11.953** | 14.562 | -0.3111 | 11.196 | — / 11.95 |
| `OPENAQ_228541` | 60th Anniversary Queen Sirikit Public Park, Loei | ภาคตะวันออกเฉียงเหนือ | 423 | 26.54 | 36.66 | **11.841** | 17.538 | 0.3907 | 10.129 | — / 11.84 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 51.51 | **11.550** | 16.302 | 0.7176 | 8.962 | — / 11.55 |
| `OPENAQ_6246375` | Thap Luang Subdistrict Administrative Organization | ภาคกลางและตะวันตก | 80 | 29.79 | 40.39 | **11.360** | 14.267 | -1.3225 | 10.599 | — / 11.36 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 29.27 | **11.189** | 18.857 | 0.6081 | -5.255 | — / 11.19 |
| `OPENAQ_225692` | Health Promotion Hospital Sob Pad, Lampang | ภาคเหนือ | 136 | 39.95 | 47.48 | **10.395** | 14.933 | 0.7335 | 7.537 | — / 10.39 |

## [v2] `vsn_tcn_patch` | `day` | `full_ecmwf` | `air4thai` (`OOT` — 201 สถานีทั้งหมด / 188 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.506** | Mean Station MAE: **6.435** | Median Station RMSE: **7.339**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 450 | 15.44 | 16.34 | **3.696** | 5.160 | 0.6729 | 0.894 | 3.70 / — |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.45 | 17.34 | **3.787** | 4.752 | -0.0041 | 2.888 | 3.79 / — |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 359 | 14.58 | 15.52 | **3.963** | 5.012 | 0.4116 | 0.938 | 3.96 / — |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 459 | 23.57 | 24.34 | **3.967** | 5.651 | 0.6190 | 0.771 | 3.97 / — |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 422 | 15.64 | 17.28 | **3.968** | 5.431 | 0.5021 | 1.640 | 3.97 / — |
| `OPENAQ_228627` | Polytechnic College, Trang | ภาคใต้ | 473 | 11.12 | 14.27 | **4.040** | 4.762 | -0.1777 | 3.151 | 4.04 / — |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 460 | 26.58 | 25.64 | **4.072** | 5.625 | 0.8177 | -0.940 | 4.07 / — |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 489 | 23.34 | 22.03 | **4.253** | 5.790 | 0.7247 | -1.311 | 4.25 / — |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 487 | 23.68 | 23.06 | **4.272** | 5.941 | 0.7591 | -0.621 | 4.27 / — |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 454 | 17.57 | 17.60 | **4.276** | 6.304 | 0.4373 | 0.023 | 4.28 / — |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 489 | 18.21 | 19.69 | **4.301** | 5.384 | 0.6922 | 1.480 | 4.30 / — |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 467 | 24.46 | 24.00 | **4.355** | 5.972 | 0.5617 | -0.461 | 4.36 / — |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 433 | 18.00 | 17.85 | **4.371** | 5.883 | 0.5546 | -0.156 | 4.37 / — |
| `OPENAQ_2326` | Thai Meteorological Department | ภาคกลางและตะวันตก | 308 | 21.50 | 22.71 | **4.374** | 5.914 | 0.6319 | 1.206 | 4.37 / — |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 488 | 21.51 | 21.21 | **4.432** | 5.853 | 0.6962 | -0.298 | 4.43 / — |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.24 | 53.12 | **32.103** | 61.200 | 0.5344 | -24.120 | 32.10 / — |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 290 | 51.82 | 46.28 | **19.709** | 44.344 | 0.6106 | -5.532 | 19.71 / — |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 273 | 46.27 | 43.24 | **18.414** | 31.973 | 0.6849 | -3.029 | 18.41 / — |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 296 | 51.23 | 47.02 | **16.402** | 27.956 | 0.7523 | -4.213 | 16.40 / — |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 473 | 21.79 | 32.89 | **14.465** | 26.302 | 0.3865 | 11.102 | 14.46 / — |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 276 | 51.06 | 48.73 | **13.641** | 20.950 | 0.7820 | -2.337 | 13.64 / — |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 294 | 37.74 | 44.48 | **12.430** | 21.021 | 0.7114 | 6.731 | 12.43 / — |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 290 | 29.31 | 40.45 | **12.152** | 17.880 | 0.4602 | 11.147 | 12.15 / — |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 446 | 22.64 | 28.84 | **12.150** | 17.419 | 0.3762 | 6.207 | 12.15 / — |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 456 | 34.75 | 29.50 | **11.479** | 19.321 | 0.5904 | -5.248 | 11.48 / — |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 479 | 19.32 | 29.20 | **10.984** | 14.180 | -0.2444 | 9.887 | 10.98 / — |
| `OPENAQ_5554539` | Phatthalung Provincial Stadium | ภาคใต้ | 482 | 11.21 | 21.39 | **10.521** | 11.566 | -5.7810 | 10.182 | 10.52 / — |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 286 | 36.46 | 43.63 | **10.439** | 13.763 | 0.7379 | 7.169 | 10.44 / — |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 275 | 12.03 | 21.12 | **9.769** | 10.390 | -3.4256 | 9.095 | 9.77 / — |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 455 | 27.72 | 29.90 | **9.629** | 16.186 | 0.8070 | 2.180 | 9.63 / — |

## [v2] `vsn_tcn_patch` | `day_night_stitched` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 190 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.643** | Mean Station MAE: **6.539** | Median Station RMSE: **7.472**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 890 | 15.44 | 16.12 | **3.523** | 4.852 | 0.7074 | 0.690 | 3.70 / 3.35 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 896 | 23.51 | 24.07 | **3.935** | 5.505 | 0.6242 | 0.560 | 3.97 / 3.90 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 831 | 15.50 | 17.35 | **4.051** | 5.365 | 0.4761 | 1.849 | 3.97 / 4.14 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 552 | 14.46 | 17.89 | **4.112** | 5.194 | -0.2243 | 3.429 | 3.79 / 4.44 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 912 | 26.47 | 25.44 | **4.138** | 5.812 | 0.8035 | -1.031 | 4.07 / 4.21 |
| `OPENAQ_6262229` | Public Park to commemorate the sixth anniversary of His Majesty the King | ภาคกลางและตะวันตก | 710 | 14.52 | 15.82 | **4.200** | 5.302 | 0.3403 | 1.301 | 3.96 / 4.44 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 889 | 17.64 | 17.68 | **4.321** | 6.277 | 0.4373 | 0.038 | 4.28 / 4.37 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 975 | 23.36 | 21.87 | **4.328** | 5.825 | 0.7225 | -1.484 | 4.25 / 4.40 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 853 | 19.10 | 21.18 | **4.358** | 5.831 | 0.8119 | 2.078 | 4.48 / 4.23 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 968 | 18.18 | 19.60 | **4.370** | 5.450 | 0.6873 | 1.421 | 4.30 / 4.44 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 923 | 24.37 | 23.77 | **4.380** | 6.008 | 0.5478 | -0.595 | 4.36 / 4.41 |
| `OPENAQ_225656` | Bang Sue District Office, Bangkok | ภาคกลางและตะวันตก | 971 | 23.70 | 23.51 | **4.402** | 5.908 | 0.7628 | -0.195 | 4.27 / 4.53 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 973 | 21.50 | 20.94 | **4.402** | 5.838 | 0.6980 | -0.557 | 4.43 / 4.37 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 860 | 17.95 | 17.50 | **4.405** | 5.934 | 0.5446 | -0.448 | 4.37 / 4.44 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 943 | 22.57 | 23.90 | **4.411** | 5.872 | 0.6579 | 1.337 | 4.44 / 4.39 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 418 | 77.35 | 54.02 | **33.264** | 63.028 | 0.5056 | -23.330 | 32.10 / 34.42 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 574 | 51.49 | 44.17 | **20.507** | 46.981 | 0.5618 | -7.322 | 19.71 / 21.32 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 541 | 47.07 | 40.47 | **18.939** | 34.390 | 0.6405 | -6.600 | 18.41 / 19.48 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 590 | 51.18 | 46.23 | **16.335** | 28.940 | 0.7346 | -4.951 | 16.40 / 16.27 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 936 | 22.06 | 33.33 | **14.697** | 25.664 | 0.4206 | 11.272 | 14.46 / 14.94 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 541 | 51.58 | 48.23 | **14.211** | 22.088 | 0.7595 | -3.351 | 13.64 / 14.80 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 584 | 37.61 | 42.54 | **12.053** | 20.496 | 0.7246 | 4.930 | 12.43 / 11.67 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 880 | 22.66 | 29.00 | **11.806** | 16.617 | 0.4347 | 6.335 | 12.15 / 11.45 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 916 | 34.64 | 30.15 | **11.065** | 18.386 | 0.6283 | -4.485 | 11.48 / 10.65 |
| `OPENAQ_1861095` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 565 | 29.58 | 38.68 | **10.711** | 15.796 | 0.5849 | 9.099 | 12.15 / 9.19 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 951 | 19.27 | 28.55 | **10.285** | 12.928 | -0.0339 | 9.278 | 10.98 / 9.57 |
| `OPENAQ_225603` | Field Crop Research Center, Rayong | ภาคตะวันออก | 44 | 22.29 | 13.26 | **10.066** | 12.555 | -0.4497 | -9.034 | 10.37 / 9.77 |
| `OPENAQ_1864570` | Provincial Electricity Authority, Hot District Branch | ภาคเหนือ | 566 | 36.43 | 43.23 | **9.936** | 13.091 | 0.7610 | 6.799 | 10.44 / 9.42 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 900 | 28.26 | 30.04 | **9.854** | 16.808 | 0.8001 | 1.785 | 9.63 / 10.08 |
| `OPENAQ_225625` | City Hall, Satun | ภาคใต้ | 289 | 12.23 | 20.90 | **9.572** | 10.247 | -3.0074 | 8.678 | 9.77 / 5.71 |

## [v2] `vsn_tcn_patch` | `night` | `full_ecmwf` | `air4thai` (`OOT` — 202 สถานีทั้งหมด / 181 สถานีที่ N >= 30)

- Median Station MAE (N>=30): **5.573** | Mean Station MAE: **6.601** | Median Station RMSE: **7.517**

### Top 15 สถานีที่แม่นยำที่สุด (Lowest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_225576` | Khai Surasinghanat | ภาคตะวันออก | 440 | 15.43 | 15.91 | **3.346** | 4.516 | 0.7435 | 0.482 | — / 3.35 |
| `OPENAQ_225634` | Rat Burana District Office,  Bangkok | ภาคกลางและตะวันตก | 437 | 23.45 | 23.79 | **3.900** | 5.347 | 0.6301 | 0.337 | — / 3.90 |
| `OPENAQ_7840` | Laem Chabang Municipal Stadium | ภาคตะวันออก | 409 | 15.36 | 17.42 | **4.136** | 5.296 | 0.4442 | 2.064 | — / 4.14 |
| `OPENAQ_225623` | Environmental Office 8 ratchaburi | ภาคกลางและตะวันตก | 452 | 26.36 | 25.24 | **4.206** | 5.997 | 0.7888 | -1.124 | — / 4.21 |
| `OPENAQ_225589` | Kanjanapisek Park | ภาคตะวันออก | 423 | 19.11 | 20.31 | **4.232** | 5.282 | 0.8446 | 1.198 | — / 4.23 |
| `OPENAQ_225600` | Trat Provincial Central Stadium | ภาคตะวันออก | 460 | 19.59 | 20.36 | **4.278** | 5.591 | 0.6779 | 0.778 | — / 4.28 |
| `OPENAQ_368404` | 60th Anniversary of Queen Sirikit Park ,Kheha Romklao Road, Lat Krabang, Bangkok | ภาคกลางและตะวันตก | 465 | 22.48 | 22.84 | **4.310** | 5.855 | 0.6827 | 0.360 | — / 4.31 |
| `OPENAQ_3345345` | Rayong Provincial Stadium | ภาคตะวันออก | 435 | 17.70 | 17.75 | **4.368** | 6.249 | 0.4372 | 0.054 | — / 4.37 |
| `OPENAQ_225684` | Army Apartment Sam Sen | ภาคกลางและตะวันตก | 485 | 21.50 | 20.68 | **4.372** | 5.823 | 0.6999 | -0.817 | — / 4.37 |
| `OPENAQ_2352` | Thonburi Power Sub-Station | ภาคกลางและตะวันตก | 469 | 22.44 | 23.94 | **4.387** | 5.873 | 0.6545 | 1.499 | — / 4.39 |
| `OPENAQ_225647` | Phra Nakhon District Office, Bangkok | ภาคกลางและตะวันตก | 486 | 23.38 | 21.72 | **4.404** | 5.859 | 0.7202 | -1.658 | — / 4.40 |
| `OPENAQ_135` | Prabadang Rehabiltation Center | ภาคกลางและตะวันตก | 456 | 24.27 | 23.54 | **4.406** | 6.046 | 0.5330 | -0.731 | — / 4.41 |
| `OPENAQ_3008643` | Chumchon Banpadang School | ภาคใต้ | 276 | 14.46 | 18.43 | **4.437** | 5.602 | -0.4538 | 3.970 | — / 4.44 |
| `OPENAQ_906` | Residence for Dept. of Mineral Resources | ภาคกลางและตะวันตก | 427 | 17.89 | 17.15 | **4.439** | 5.985 | 0.5343 | -0.745 | — / 4.44 |
| `OPENAQ_368403` | Chatuchak Park | ภาคกลางและตะวันตก | 479 | 18.15 | 19.51 | **4.441** | 5.515 | 0.6824 | 1.360 | — / 4.44 |

### Top 15 สถานีที่คลาดเคลื่อนสูงสุด (Highest MAE)
| Station | Name | Region | N | Obs Mean | Pred Mean | MAE | RMSE | R² | Bias | Day / Night MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPENAQ_1896763` | Pai Airport | ภาคเหนือ | 209 | 77.46 | 54.92 | **34.425** | 64.803 | 0.4768 | -22.540 | — / 34.42 |
| `OPENAQ_387660` | Mueang Na Subdistrict Municipality Office | ภาคเหนือ | 284 | 51.16 | 42.01 | **21.322** | 49.529 | 0.5116 | -9.150 | — / 21.32 |
| `OPENAQ_225693` | Debaratana Vejjanukul Hospital, Mae Chaem | ภาคเหนือ | 268 | 47.88 | 37.65 | **19.475** | 36.688 | 0.5964 | -10.239 | — / 19.48 |
| `OPENAQ_387511` | Wiang Subdistrict Disaster Prevention and Mitigation Center | ภาคเหนือ | 294 | 51.13 | 45.44 | **16.269** | 29.897 | 0.7168 | -5.695 | — / 16.27 |
| `OPENAQ_225648` | Natural Resources and Environment Office, Mae Hongson | ภาคเหนือ | 463 | 22.34 | 33.78 | **14.935** | 24.996 | 0.4548 | 11.446 | — / 14.94 |
| `OPENAQ_388962` | Li District Office | ภาคเหนือ | 265 | 52.12 | 47.71 | **14.805** | 23.214 | 0.7364 | -4.408 | — / 14.80 |
| `OPENAQ_3291325` | Mae Sariang District Office | ภาคเหนือ | 290 | 37.47 | 40.57 | **11.671** | 19.949 | 0.7381 | 3.105 | — / 11.67 |
| `OPENAQ_351927` | Le Thai Community Park | ภาคเหนือ | 434 | 22.68 | 29.15 | **11.452** | 15.750 | 0.4943 | 6.467 | — / 11.45 |
| `OPENAQ_6325480` | Erawan National Park | ภาคกลางและตะวันตก | 56 | 10.52 | 21.67 | **11.153** | 11.965 | -1.8133 | 11.153 | — / 11.15 |
| `OPENAQ_225585` | Chom Nan Chaloem Phrakiat Public Park | ภาคเหนือ | 460 | 34.53 | 30.80 | **10.655** | 17.409 | 0.6660 | -3.727 | — / 10.65 |
| `OPENAQ_225609` | Nakhonsawan Irrigation Project | ภาคกลางและตะวันตก | 132 | 34.16 | 34.82 | **10.346** | 13.742 | 0.3855 | 0.662 | — / 10.35 |
| `OPENAQ_1785692` | Nong Bueng Kan Park | ภาคตะวันออกเฉียงเหนือ | 445 | 28.81 | 30.20 | **10.084** | 17.420 | 0.7935 | 1.382 | — / 10.08 |
| `OPENAQ_225626` | Non-Formal Education Centre, Mea Sot | ภาคเหนือ | 128 | 37.68 | 38.21 | **10.070** | 12.911 | 0.6458 | 0.531 | — / 10.07 |
| `OPENAQ_225570` | Meteorological stations, Lampang | ภาคเหนือ | 136 | 42.55 | 47.84 | **9.608** | 12.956 | 0.8216 | 5.290 | — / 9.61 |
| `OPENAQ_1650687` | Phaya Thaen Public Park-1620662 | ภาคตะวันออกเฉียงเหนือ | 472 | 19.23 | 27.89 | **9.575** | 11.519 | 0.1796 | 8.660 | — / 9.57 |
