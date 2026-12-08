Boosting: mean absolute SHAP value (log-odds) per feature on held-out households, comparison sample (8,441 non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.

| feature | mean |SHAP| | mean SHAP | block | channel | measure |
|---|---|---|---|---|---|
| nbr_share_private_elec | 0.10208 | 0.00204 | N | (not a channel) | nbr_share_private_elec |
| hh_caste_OBC | 0.06809 | 0.00041 | C | (not a channel) | hh_caste_OBC |
| net_visitcome_eigenvector | 0.06487 | -0.00259 | O | visitcome | eigenvector |
| hh_electricity_YES_PRIVATE | 0.06281 | -0.00311 | C | (not a channel) | hh_electricity_YES_PRIVATE |
| nbr_mean_rooms | 0.05360 | 0.00418 | N | (not a channel) | nbr_mean_rooms |
| hh_caste_GENERAL | 0.05051 | 0.00138 | C | (not a channel) | hh_caste_GENERAL |
| nbr_mean_beds | 0.04725 | -0.00123 | N | (not a channel) | nbr_mean_beds |
| net_visitgo_eigenvector | 0.04534 | -0.00521 | O | visitgo | eigenvector |
| hh_religion_HINDUISM | 0.04164 | -0.00202 | C | (not a channel) | hh_religion_HINDUISM |
| net_rel_harmonic_closeness | 0.04023 | -0.00551 | O | rel | harmonic_closeness |
| nbr_same_electricity | 0.03975 | -0.00151 | N | (not a channel) | nbr_same_electricity |
| nbr_same_roof | 0.03790 | 0.00115 | N | (not a channel) | nbr_same_roof |
| net_visitcome_leaders_within3 | 0.03125 | 0.00065 | L | visitcome | leaders_within3 |
| net_keroricego_eigenvector | 0.02768 | 0.00166 | O | keroricego | eigenvector |
| net_keroricecome_eigenvector | 0.02710 | -0.00057 | O | keroricecome | eigenvector |
| hh_latrine_NONE | 0.02706 | -0.00033 | C | (not a channel) | hh_latrine_NONE |
| net_giveadvice_eigenvector | 0.02690 | -0.00295 | O | giveadvice | eigenvector |
| hh_electricity_YES_GOVERNMENT | 0.02543 | 0.00158 | C | (not a channel) | hh_electricity_YES_GOVERNMENT |
| net_giveadvice_harmonic_closeness | 0.02135 | 0.00072 | O | giveadvice | harmonic_closeness |
| net_nonrel_harmonic_closeness | 0.02135 | -0.00032 | O | nonrel | harmonic_closeness |
| net_lendmoney_harmonic_closeness | 0.01730 | -0.00405 | O | lendmoney | harmonic_closeness |
| net_nonrel_leaders_within3 | 0.01474 | 0.00198 | L | nonrel | leaders_within3 |
| net_visitgo_leaders_within3 | 0.01463 | -0.00079 | L | visitgo | leaders_within3 |
| net_keroricecome_harmonic_closeness | 0.01415 | 0.00049 | O | keroricecome | harmonic_closeness |
| net_rel_eigenvector | 0.01249 | 0.00527 | O | rel | eigenvector |
| nbr_same_religion | 0.01189 | -0.00132 | N | (not a channel) | nbr_same_religion |
| net_giveadvice_betweenness | 0.01173 | -0.00111 | O | giveadvice | betweenness |
| nbr_mean_abs_beds_diff | 0.01123 | -0.00025 | N | (not a channel) | nbr_mean_abs_beds_diff |
| net_helpdecision_avg_nbr_degree | 0.01041 | 0.00059 | O | helpdecision | avg_nbr_degree |
| net_nonrel_betweenness | 0.01027 | -0.00111 | O | nonrel | betweenness |
| net_medic_betweenness | 0.00964 | -0.00013 | O | medic | betweenness |
| net_keroricecome_reach2 | 0.00962 | 0.00003 | O | keroricecome | reach2 |
| nbr_mean_abs_rooms_diff | 0.00949 | 0.00038 | N | (not a channel) | nbr_mean_abs_rooms_diff |
| net_visitgo_harmonic_closeness | 0.00940 | 0.00149 | O | visitgo | harmonic_closeness |
| hh_latrine_OWNED | 0.00826 | 0.00020 | C | (not a channel) | hh_latrine_OWNED |
| hh_religion_ISLAM | 0.00826 | -0.00066 | C | (not a channel) | hh_religion_ISLAM |
| net_nonrel_eigenvector | 0.00824 | -0.00046 | O | nonrel | eigenvector |
| net_lendmoney_eigenvector | 0.00819 | 0.00133 | O | lendmoney | eigenvector |
| net_borrowmoney_reach2 | 0.00764 | -0.00024 | O | borrowmoney | reach2 |
| net_visitgo_avg_nbr_degree | 0.00755 | 0.00250 | O | visitgo | avg_nbr_degree |
| hh_caste_UNKNOWN | 0.00728 | 0.00059 | C | (not a channel) | hh_caste_UNKNOWN |
| net_medic_harmonic_closeness | 0.00702 | 0.00039 | O | medic | harmonic_closeness |
| net_visitcome_betweenness | 0.00689 | 0.00044 | O | visitcome | betweenness |
| nbr_same_caste | 0.00678 | 0.00004 | N | (not a channel) | nbr_same_caste |
| hh_roof5 | 0.00666 | -0.00016 | C | (not a channel) | hh_roof5 |
| net_keroricego_leader_share_nbrs | 0.00632 | -0.00025 | L | keroricego | leader_share_nbrs |
| net_visitcome_leaders_within2 | 0.00614 | 0.00024 | L | visitcome | leaders_within2 |
| net_nonrel_avg_nbr_degree | 0.00553 | -0.00023 | O | nonrel | avg_nbr_degree |
| net_nonrel_reach2 | 0.00550 | -0.00005 | O | nonrel | reach2 |
| net_visitcome_avg_nbr_degree | 0.00544 | 0.00046 | O | visitcome | avg_nbr_degree |
| net_keroricego_harmonic_closeness | 0.00539 | -0.00031 | O | keroricego | harmonic_closeness |
| net_keroricego_reach2 | 0.00503 | -0.00004 | O | keroricego | reach2 |
| hh_roof2 | 0.00467 | 0.00059 | C | (not a channel) | hh_roof2 |
| net_visitcome_harmonic_closeness | 0.00440 | 0.00085 | O | visitcome | harmonic_closeness |
| net_rel_leader_share_nbrs | 0.00425 | -0.00007 | L | rel | leader_share_nbrs |
| net_lendmoney_reach2 | 0.00422 | 0.00001 | O | lendmoney | reach2 |
| net_medic_reach2 | 0.00418 | 0.00060 | O | medic | reach2 |
| net_keroricecome_leader_share_nbrs | 0.00417 | 0.00003 | L | keroricecome | leader_share_nbrs |
| net_helpdecision_harmonic_closeness | 0.00405 | 0.00089 | O | helpdecision | harmonic_closeness |
| net_borrowmoney_eigenvector | 0.00402 | 0.00001 | O | borrowmoney | eigenvector |
| hh_beds | 0.00379 | -0.00034 | C | (not a channel) | hh_beds |
| net_keroricego_leaders_within3 | 0.00365 | 0.00052 | L | keroricego | leaders_within3 |
| net_borrowmoney_leaders_within3 | 0.00355 | -0.00018 | L | borrowmoney | leaders_within3 |
| net_visitcome_clustering | 0.00333 | -0.00032 | O | visitcome | clustering |
| net_helpdecision_eigenvector | 0.00321 | 0.00068 | O | helpdecision | eigenvector |
| net_templecompany_harmonic_closeness | 0.00321 | 0.00014 | O | templecompany | harmonic_closeness |
| net_visitgo_leaders_within2 | 0.00311 | -0.00046 | L | visitgo | leaders_within2 |
| net_borrowmoney_leaders_within2 | 0.00310 | -0.00026 | L | borrowmoney | leaders_within2 |
| net_helpdecision_reach2 | 0.00304 | 0.00058 | O | helpdecision | reach2 |
| net_rel_avg_nbr_degree | 0.00303 | 0.00003 | O | rel | avg_nbr_degree |
| net_borrowmoney_harmonic_closeness | 0.00302 | 0.00086 | O | borrowmoney | harmonic_closeness |
| net_nonrel_leader_share_nbrs | 0.00288 | -0.00046 | L | nonrel | leader_share_nbrs |
| net_lendmoney_betweenness | 0.00282 | 0.00019 | O | lendmoney | betweenness |
| net_lendmoney_avg_nbr_degree | 0.00254 | 0.00048 | O | lendmoney | avg_nbr_degree |
| net_nonrel_kcore | 0.00250 | 0.00064 | O | nonrel | kcore |
| net_keroricecome_clustering | 0.00236 | 0.00001 | O | keroricecome | clustering |
| net_keroricego_kcore | 0.00227 | -0.00015 | O | keroricego | kcore |
| net_keroricecome_leaders_within3 | 0.00209 | 0.00113 | L | keroricecome | leaders_within3 |
| net_keroricecome_degree | 0.00205 | 0.00013 | O | keroricecome | degree |
| net_visitcome_kcore | 0.00203 | -0.00008 | O | visitcome | kcore |
| net_visitgo_reach2 | 0.00197 | 0.00078 | O | visitgo | reach2 |
| net_visitcome_reach2 | 0.00192 | -0.00005 | O | visitcome | reach2 |
| hh_caste_SC | 0.00192 | -0.00037 | C | (not a channel) | hh_caste_SC |
| net_giveadvice_avg_nbr_degree | 0.00191 | 0.00003 | O | giveadvice | avg_nbr_degree |
| net_helpdecision_leaders_within2 | 0.00188 | 0.00040 | L | helpdecision | leaders_within2 |
| net_keroricego_avg_nbr_degree | 0.00183 | 0.00028 | O | keroricego | avg_nbr_degree |
| net_keroricecome_leaders_within2 | 0.00183 | 0.00031 | L | keroricecome | leaders_within2 |
| net_giveadvice_reach2 | 0.00177 | 0.00025 | O | giveadvice | reach2 |
| net_medic_leader_dist_3plus | 0.00175 | -0.00029 | L | medic | leader_dist_3plus |
| hh_caste_MINORITY | 0.00160 | 0.00037 | C | (not a channel) | hh_caste_MINORITY |
| net_nonrel_degree | 0.00155 | -0.00013 | O | nonrel | degree |
| net_lendmoney_degree | 0.00155 | -0.00016 | O | lendmoney | degree |
| net_medic_avg_nbr_degree | 0.00154 | -0.00002 | O | medic | avg_nbr_degree |
| net_giveadvice_leaders_within3 | 0.00149 | 0.00009 | L | giveadvice | leaders_within3 |
| net_borrowmoney_avg_nbr_degree | 0.00147 | 0.00031 | O | borrowmoney | avg_nbr_degree |
| net_visitgo_betweenness | 0.00141 | 0.00017 | O | visitgo | betweenness |
| net_borrowmoney_clustering | 0.00140 | -0.00036 | O | borrowmoney | clustering |
| net_nonrel_clustering | 0.00135 | -0.00011 | O | nonrel | clustering |
| net_nonrel_leader_dist_3plus | 0.00134 | -0.00020 | L | nonrel | leader_dist_3plus |
| hh_roof3 | 0.00133 | -0.00032 | C | (not a channel) | hh_roof3 |
| hh_rooms | 0.00132 | 0.00016 | C | (not a channel) | hh_rooms |
| net_keroricego_leaders_within2 | 0.00131 | -0.00036 | L | keroricego | leaders_within2 |
| net_keroricecome_avg_nbr_degree | 0.00123 | 0.00003 | O | keroricecome | avg_nbr_degree |
| net_keroricego_betweenness | 0.00115 | -0.00003 | O | keroricego | betweenness |
| net_medic_leaders_within2 | 0.00113 | 0.00008 | L | medic | leaders_within2 |
| net_rel_reach2 | 0.00111 | -0.00008 | O | rel | reach2 |
| hh_ownrent_GIVEN_BY_GOVERNMENT | 0.00108 | 0.00018 | C | (not a channel) | hh_ownrent_GIVEN_BY_GOVERNMENT |
| net_keroricego_clustering | 0.00104 | -0.00005 | O | keroricego | clustering |
| net_medic_clustering | 0.00103 | -0.00018 | O | medic | clustering |
| net_visitcome_leader_share_nbrs | 0.00102 | 0.00001 | L | visitcome | leader_share_nbrs |
| net_helpdecision_leaders_within3 | 0.00101 | 0.00033 | L | helpdecision | leaders_within3 |
| net_giveadvice_degree | 0.00097 | 0.00003 | O | giveadvice | degree |
| net_lendmoney_leaders_within3 | 0.00097 | 0.00006 | L | lendmoney | leaders_within3 |
| net_lendmoney_kcore | 0.00091 | -0.00059 | O | lendmoney | kcore |
| net_lendmoney_leader_share_nbrs | 0.00088 | 0.00005 | L | lendmoney | leader_share_nbrs |
| net_rel_leaders_within3 | 0.00080 | 0.00021 | L | rel | leaders_within3 |
| net_keroricecome_kcore | 0.00076 | -0.00012 | O | keroricecome | kcore |
| net_lendmoney_leaders_within2 | 0.00074 | -0.00015 | L | lendmoney | leaders_within2 |
| net_medic_leaders_within3 | 0.00072 | -0.00025 | L | medic | leaders_within3 |
| net_rel_betweenness | 0.00069 | 0.00011 | O | rel | betweenness |
| caste_from_individual | 0.00065 | 0.00024 | C | (not a channel) | caste_from_individual |
| net_borrowmoney_leader_share_nbrs | 0.00064 | 0.00015 | L | borrowmoney | leader_share_nbrs |
| net_rel_leaders_within2 | 0.00062 | -0.00005 | L | rel | leaders_within2 |
| net_keroricego_leaders_within1 | 0.00062 | 0.00009 | L | keroricego | leaders_within1 |
| net_helpdecision_leaders_within1 | 0.00061 | 0.00017 | L | helpdecision | leaders_within1 |
| hh_ownrent_OWNED | 0.00060 | -0.00007 | C | (not a channel) | hh_ownrent_OWNED |
| net_helpdecision_leader_dist_2 | 0.00057 | 0.00011 | L | helpdecision | leader_dist_2 |
| net_giveadvice_kcore | 0.00053 | 0.00014 | O | giveadvice | kcore |
| net_rel_degree | 0.00050 | -0.00002 | O | rel | degree |
| net_helpdecision_betweenness | 0.00047 | 0.00007 | O | helpdecision | betweenness |
| net_templecompany_eigenvector | 0.00047 | 0.00002 | O | templecompany | eigenvector |
| net_visitgo_clustering | 0.00046 | 0.00010 | O | visitgo | clustering |
| net_borrowmoney_kcore | 0.00041 | 0.00026 | O | borrowmoney | kcore |
| net_lendmoney_clustering | 0.00040 | -0.00005 | O | lendmoney | clustering |
| net_medic_leader_share_nbrs | 0.00039 | 0.00007 | L | medic | leader_share_nbrs |
| net_keroricecome_betweenness | 0.00037 | 0.00012 | O | keroricecome | betweenness |
| net_helpdecision_leader_dist_3plus | 0.00033 | -0.00001 | L | helpdecision | leader_dist_3plus |
| net_helpdecision_leader_share_nbrs | 0.00032 | 0.00005 | L | helpdecision | leader_share_nbrs |
| net_templecompany_reach2 | 0.00031 | -0.00016 | O | templecompany | reach2 |
| net_templecompany_avg_nbr_degree | 0.00031 | 0.00005 | O | templecompany | avg_nbr_degree |
| net_borrowmoney_degree | 0.00028 | 0.00004 | O | borrowmoney | degree |
| net_keroricego_leader_dist_3plus | 0.00026 | 0.00002 | L | keroricego | leader_dist_3plus |
| net_giveadvice_leaders_within2 | 0.00025 | -0.00005 | L | giveadvice | leaders_within2 |
| net_medic_kcore | 0.00023 | 0.00009 | O | medic | kcore |
| net_visitgo_degree | 0.00020 | 0.00014 | O | visitgo | degree |
| net_giveadvice_clustering | 0.00019 | -0.00005 | O | giveadvice | clustering |
| net_nonrel_leaders_within2 | 0.00018 | 0.00002 | L | nonrel | leaders_within2 |
| hh_roof4 | 0.00018 | 0.00003 | C | (not a channel) | hh_roof4 |
| net_nonrel_leaders_within1 | 0.00017 | 0.00004 | L | nonrel | leaders_within1 |
| hh_ownrent_RENTED | 0.00016 | 0.00001 | C | (not a channel) | hh_ownrent_RENTED |
| net_templecompany_degree | 0.00016 | -0.00001 | O | templecompany | degree |
| net_keroricecome_leaders_within1 | 0.00014 | -0.00005 | L | keroricecome | leaders_within1 |
| net_borrowmoney_betweenness | 0.00013 | 0.00002 | O | borrowmoney | betweenness |
| hh_ownrent_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_ownrent_UNKNOWN |
| net_templecompany_leader_dist_none | 0.00000 | 0.00000 | L | templecompany | leader_dist_none |
| net_templecompany_leaders_within3 | 0.00000 | 0.00000 | L | templecompany | leaders_within3 |
| net_visitgo_leader_share_nbrs | 0.00000 | 0.00000 | L | visitgo | leader_share_nbrs |
| net_visitgo_leaders_within1 | 0.00000 | 0.00000 | L | visitgo | leaders_within1 |
| net_templecompany_leaders_within2 | 0.00000 | 0.00000 | L | templecompany | leaders_within2 |
| net_templecompany_leaders_within1 | 0.00000 | 0.00000 | L | templecompany | leaders_within1 |
| net_templecompany_leader_share_nbrs | 0.00000 | 0.00000 | L | templecompany | leader_share_nbrs |
| net_templecompany_leader_dist_3plus | 0.00000 | 0.00000 | L | templecompany | leader_dist_3plus |
| net_visitgo_leader_dist_3plus | 0.00000 | 0.00000 | L | visitgo | leader_dist_3plus |
| net_templecompany_leader_dist_2 | 0.00000 | 0.00000 | L | templecompany | leader_dist_2 |
| net_templecompany_leader_dist_1 | 0.00000 | 0.00000 | L | templecompany | leader_dist_1 |
| net_templecompany_kcore | 0.00000 | 0.00000 | O | templecompany | kcore |
| hh_electricity_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_electricity_UNKNOWN |
| hh_electricity_NO | 0.00000 | 0.00000 | C | (not a channel) | hh_electricity_NO |
| hh_caste_ST | 0.00000 | 0.00000 | C | (not a channel) | hh_caste_ST |
| net_visitgo_leader_dist_none | 0.00000 | 0.00000 | L | visitgo | leader_dist_none |
| net_visitgo_leader_dist_2 | 0.00000 | 0.00000 | L | visitgo | leader_dist_2 |
| net_visitcome_leaders_within1 | 0.00000 | 0.00000 | L | visitcome | leaders_within1 |
| net_visitcome_leader_dist_1 | 0.00000 | 0.00000 | L | visitcome | leader_dist_1 |
| hh_religion_CHRISTIANITY | 0.00000 | 0.00000 | C | (not a channel) | hh_religion_CHRISTIANITY |
| net_templecompany_clustering | 0.00000 | 0.00000 | O | templecompany | clustering |
| net_visitcome_leader_dist_3plus | 0.00000 | 0.00000 | L | visitcome | leader_dist_3plus |
| hh_ownrent_OWNED_BUT_SHARED | 0.00000 | 0.00000 | C | (not a channel) | hh_ownrent_OWNED_BUT_SHARED |
| hh_ownrent_LEASED | 0.00000 | 0.00000 | C | (not a channel) | hh_ownrent_LEASED |
| net_visitcome_leader_dist_2 | 0.00000 | 0.00000 | L | visitcome | leader_dist_2 |
| hh_roof1 | 0.00000 | 0.00000 | C | (not a channel) | hh_roof1 |
| net_visitgo_leader_dist_1 | 0.00000 | 0.00000 | L | visitgo | leader_dist_1 |
| hh_latrine_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_latrine_UNKNOWN |
| nbr_caste_defined | 0.00000 | 0.00000 | N | (not a channel) | nbr_caste_defined |
| net_visitcome_degree | 0.00000 | 0.00000 | O | visitcome | degree |
| nbr_has_ties | 0.00000 | 0.00000 | N | (not a channel) | nbr_has_ties |
| hh_latrine_COMMON | 0.00000 | 0.00000 | C | (not a channel) | hh_latrine_COMMON |
| net_visitgo_kcore | 0.00000 | 0.00000 | O | visitgo | kcore |
| net_visitcome_leader_dist_none | 0.00000 | 0.00000 | L | visitcome | leader_dist_none |
| net_rel_leader_dist_2 | 0.00000 | 0.00000 | L | rel | leader_dist_2 |
| net_templecompany_betweenness | 0.00000 | 0.00000 | O | templecompany | betweenness |
| net_keroricecome_leader_dist_2 | 0.00000 | 0.00000 | L | keroricecome | leader_dist_2 |
| net_helpdecision_leader_dist_1 | 0.00000 | 0.00000 | L | helpdecision | leader_dist_1 |
| net_medic_leaders_within1 | 0.00000 | 0.00000 | L | medic | leaders_within1 |
| net_medic_leader_dist_none | 0.00000 | 0.00000 | L | medic | leader_dist_none |
| net_medic_leader_dist_2 | 0.00000 | 0.00000 | L | medic | leader_dist_2 |
| net_medic_leader_dist_1 | 0.00000 | 0.00000 | L | medic | leader_dist_1 |
| net_helpdecision_leader_dist_none | 0.00000 | 0.00000 | L | helpdecision | leader_dist_none |
| net_medic_eigenvector | 0.00000 | 0.00000 | O | medic | eigenvector |
| net_medic_degree | 0.00000 | 0.00000 | O | medic | degree |
| net_keroricecome_leader_dist_1 | 0.00000 | 0.00000 | L | keroricecome | leader_dist_1 |
| net_keroricecome_leader_dist_3plus | 0.00000 | 0.00000 | L | keroricecome | leader_dist_3plus |
| net_borrowmoney_leader_dist_1 | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_1 |
| net_lendmoney_leaders_within1 | 0.00000 | 0.00000 | L | lendmoney | leaders_within1 |
| net_keroricecome_leader_dist_none | 0.00000 | 0.00000 | L | keroricecome | leader_dist_none |
| net_lendmoney_leader_dist_none | 0.00000 | 0.00000 | L | lendmoney | leader_dist_none |
| net_lendmoney_leader_dist_3plus | 0.00000 | 0.00000 | L | lendmoney | leader_dist_3plus |
| net_lendmoney_leader_dist_2 | 0.00000 | 0.00000 | L | lendmoney | leader_dist_2 |
| net_lendmoney_leader_dist_1 | 0.00000 | 0.00000 | L | lendmoney | leader_dist_1 |
| net_keroricego_degree | 0.00000 | 0.00000 | O | keroricego | degree |
| net_keroricego_leader_dist_1 | 0.00000 | 0.00000 | L | keroricego | leader_dist_1 |
| net_keroricego_leader_dist_2 | 0.00000 | 0.00000 | L | keroricego | leader_dist_2 |
| net_helpdecision_kcore | 0.00000 | 0.00000 | O | helpdecision | kcore |
| net_helpdecision_degree | 0.00000 | 0.00000 | O | helpdecision | degree |
| net_helpdecision_clustering | 0.00000 | 0.00000 | O | helpdecision | clustering |
| net_giveadvice_leaders_within1 | 0.00000 | 0.00000 | L | giveadvice | leaders_within1 |
| net_borrowmoney_leader_dist_2 | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_2 |
| net_rel_leaders_within1 | 0.00000 | 0.00000 | L | rel | leaders_within1 |
| net_borrowmoney_leader_dist_3plus | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_3plus |
| net_rel_leader_dist_none | 0.00000 | 0.00000 | L | rel | leader_dist_none |
| net_rel_leader_dist_3plus | 0.00000 | 0.00000 | L | rel | leader_dist_3plus |
| net_keroricego_leader_dist_none | 0.00000 | 0.00000 | L | keroricego | leader_dist_none |
| net_rel_leader_dist_1 | 0.00000 | 0.00000 | L | rel | leader_dist_1 |
| net_rel_kcore | 0.00000 | 0.00000 | O | rel | kcore |
| net_borrowmoney_leader_dist_none | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_none |
| net_rel_clustering | 0.00000 | 0.00000 | O | rel | clustering |
| net_borrowmoney_leaders_within1 | 0.00000 | 0.00000 | L | borrowmoney | leaders_within1 |
| net_giveadvice_leader_dist_1 | 0.00000 | 0.00000 | L | giveadvice | leader_dist_1 |
| net_giveadvice_leader_dist_2 | 0.00000 | 0.00000 | L | giveadvice | leader_dist_2 |
| net_nonrel_leader_dist_none | 0.00000 | 0.00000 | L | nonrel | leader_dist_none |
| net_giveadvice_leader_dist_3plus | 0.00000 | 0.00000 | L | giveadvice | leader_dist_3plus |
| net_nonrel_leader_dist_2 | 0.00000 | 0.00000 | L | nonrel | leader_dist_2 |
| net_nonrel_leader_dist_1 | 0.00000 | 0.00000 | L | nonrel | leader_dist_1 |
| net_giveadvice_leader_dist_none | 0.00000 | 0.00000 | L | giveadvice | leader_dist_none |
| net_giveadvice_leader_share_nbrs | 0.00000 | 0.00000 | L | giveadvice | leader_share_nbrs |
| surveyed | 0.00000 | 0.00000 | C | (not a channel) | surveyed |
