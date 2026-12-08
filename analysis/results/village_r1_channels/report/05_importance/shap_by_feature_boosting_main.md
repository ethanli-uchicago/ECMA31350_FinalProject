Boosting: mean absolute SHAP value (log-odds) per feature on held-out households, main sample (3,800 surveyed non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.

| feature | mean |SHAP| | mean SHAP | block | channel | measure |
|---|---|---|---|---|---|
| nbr_same_electricity | 0.06910 | 0.00417 | N | (not a channel) | nbr_same_electricity |
| nbr_mean_beds | 0.05205 | -0.00406 | N | (not a channel) | nbr_mean_beds |
| nbr_share_private_elec | 0.04715 | 0.00585 | N | (not a channel) | nbr_share_private_elec |
| hh_caste_SC | 0.03883 | 0.00074 | C | (not a channel) | hh_caste_SC |
| hh_electricity_YES_PRIVATE | 0.03452 | 0.00191 | C | (not a channel) | hh_electricity_YES_PRIVATE |
| hh_caste_GENERAL | 0.03257 | 0.00202 | C | (not a channel) | hh_caste_GENERAL |
| net_visitgo_eigenvector | 0.03220 | -0.00160 | O | visitgo | eigenvector |
| net_nonrel_leaders_within3 | 0.03114 | -0.00117 | L | nonrel | leaders_within3 |
| net_visitcome_eigenvector | 0.02924 | 0.00220 | O | visitcome | eigenvector |
| net_nonrel_betweenness | 0.02909 | -0.00228 | O | nonrel | betweenness |
| nbr_same_caste | 0.02722 | -0.00279 | N | (not a channel) | nbr_same_caste |
| net_keroricego_eigenvector | 0.02359 | 0.00300 | O | keroricego | eigenvector |
| net_nonrel_avg_nbr_degree | 0.02286 | 0.00230 | O | nonrel | avg_nbr_degree |
| net_giveadvice_betweenness | 0.02106 | -0.00010 | O | giveadvice | betweenness |
| net_giveadvice_harmonic_closeness | 0.01751 | -0.00249 | O | giveadvice | harmonic_closeness |
| nbr_mean_abs_rooms_diff | 0.01721 | 0.00180 | N | (not a channel) | nbr_mean_abs_rooms_diff |
| net_visitgo_avg_nbr_degree | 0.01642 | 0.00089 | O | visitgo | avg_nbr_degree |
| net_giveadvice_eigenvector | 0.01544 | 0.00020 | O | giveadvice | eigenvector |
| nbr_mean_rooms | 0.01460 | 0.00036 | N | (not a channel) | nbr_mean_rooms |
| nbr_same_religion | 0.01430 | -0.00230 | N | (not a channel) | nbr_same_religion |
| hh_caste_OBC | 0.01377 | 0.00035 | C | (not a channel) | hh_caste_OBC |
| net_visitcome_leaders_within3 | 0.01366 | -0.00197 | L | visitcome | leaders_within3 |
| net_nonrel_leader_share_nbrs | 0.01221 | -0.00033 | L | nonrel | leader_share_nbrs |
| net_visitgo_leaders_within3 | 0.01178 | -0.00101 | L | visitgo | leaders_within3 |
| net_rel_eigenvector | 0.01174 | -0.00027 | O | rel | eigenvector |
| net_visitcome_avg_nbr_degree | 0.01171 | 0.00123 | O | visitcome | avg_nbr_degree |
| nbr_same_roof | 0.01064 | 0.00018 | N | (not a channel) | nbr_same_roof |
| net_giveadvice_avg_nbr_degree | 0.01021 | 0.00099 | O | giveadvice | avg_nbr_degree |
| hh_electricity_YES_GOVERNMENT | 0.00998 | -0.00003 | C | (not a channel) | hh_electricity_YES_GOVERNMENT |
| net_rel_harmonic_closeness | 0.00945 | -0.00024 | O | rel | harmonic_closeness |
| net_visitcome_betweenness | 0.00936 | 0.00099 | O | visitcome | betweenness |
| net_keroricecome_eigenvector | 0.00896 | 0.00158 | O | keroricecome | eigenvector |
| nbr_mean_abs_beds_diff | 0.00880 | 0.00063 | N | (not a channel) | nbr_mean_abs_beds_diff |
| net_medic_betweenness | 0.00879 | 0.00035 | O | medic | betweenness |
| hh_roof5 | 0.00869 | -0.00014 | C | (not a channel) | hh_roof5 |
| net_nonrel_reach2 | 0.00866 | -0.00007 | O | nonrel | reach2 |
| net_helpdecision_avg_nbr_degree | 0.00853 | -0.00047 | O | helpdecision | avg_nbr_degree |
| net_rel_leader_share_nbrs | 0.00843 | -0.00026 | L | rel | leader_share_nbrs |
| net_nonrel_eigenvector | 0.00825 | 0.00164 | O | nonrel | eigenvector |
| net_keroricecome_reach2 | 0.00797 | 0.00016 | O | keroricecome | reach2 |
| net_borrowmoney_harmonic_closeness | 0.00790 | -0.00031 | O | borrowmoney | harmonic_closeness |
| net_visitcome_harmonic_closeness | 0.00775 | -0.00061 | O | visitcome | harmonic_closeness |
| net_visitgo_harmonic_closeness | 0.00759 | 0.00144 | O | visitgo | harmonic_closeness |
| net_rel_betweenness | 0.00721 | 0.00054 | O | rel | betweenness |
| net_nonrel_clustering | 0.00707 | -0.00021 | O | nonrel | clustering |
| net_keroricego_reach2 | 0.00679 | 0.00075 | O | keroricego | reach2 |
| net_borrowmoney_eigenvector | 0.00665 | -0.00051 | O | borrowmoney | eigenvector |
| net_borrowmoney_leaders_within3 | 0.00644 | 0.00030 | L | borrowmoney | leaders_within3 |
| net_visitgo_clustering | 0.00632 | 0.00029 | O | visitgo | clustering |
| net_borrowmoney_reach2 | 0.00604 | 0.00129 | O | borrowmoney | reach2 |
| net_keroricego_leaders_within3 | 0.00586 | 0.00075 | L | keroricego | leaders_within3 |
| net_helpdecision_betweenness | 0.00582 | -0.00017 | O | helpdecision | betweenness |
| net_borrowmoney_betweenness | 0.00579 | 0.00035 | O | borrowmoney | betweenness |
| net_templecompany_harmonic_closeness | 0.00579 | 0.00072 | O | templecompany | harmonic_closeness |
| net_nonrel_harmonic_closeness | 0.00573 | 0.00082 | O | nonrel | harmonic_closeness |
| net_keroricecome_avg_nbr_degree | 0.00563 | -0.00101 | O | keroricecome | avg_nbr_degree |
| net_medic_harmonic_closeness | 0.00550 | 0.00068 | O | medic | harmonic_closeness |
| net_helpdecision_harmonic_closeness | 0.00542 | 0.00083 | O | helpdecision | harmonic_closeness |
| net_keroricego_leader_share_nbrs | 0.00538 | -0.00012 | L | keroricego | leader_share_nbrs |
| hh_roof4 | 0.00520 | -0.00044 | C | (not a channel) | hh_roof4 |
| hh_roof3 | 0.00503 | -0.00162 | C | (not a channel) | hh_roof3 |
| net_nonrel_kcore | 0.00482 | 0.00057 | O | nonrel | kcore |
| net_keroricecome_harmonic_closeness | 0.00475 | 0.00044 | O | keroricecome | harmonic_closeness |
| net_lendmoney_harmonic_closeness | 0.00472 | 0.00071 | O | lendmoney | harmonic_closeness |
| net_keroricego_betweenness | 0.00470 | 0.00008 | O | keroricego | betweenness |
| net_templecompany_avg_nbr_degree | 0.00459 | 0.00032 | O | templecompany | avg_nbr_degree |
| net_visitgo_betweenness | 0.00449 | 0.00011 | O | visitgo | betweenness |
| net_giveadvice_degree | 0.00421 | 0.00024 | O | giveadvice | degree |
| net_lendmoney_leaders_within3 | 0.00419 | -0.00013 | L | lendmoney | leaders_within3 |
| net_helpdecision_leader_share_nbrs | 0.00414 | 0.00067 | L | helpdecision | leader_share_nbrs |
| net_keroricego_harmonic_closeness | 0.00398 | 0.00103 | O | keroricego | harmonic_closeness |
| net_lendmoney_avg_nbr_degree | 0.00398 | -0.00036 | O | lendmoney | avg_nbr_degree |
| net_keroricecome_betweenness | 0.00384 | -0.00013 | O | keroricecome | betweenness |
| net_visitcome_leaders_within2 | 0.00369 | 0.00163 | L | visitcome | leaders_within2 |
| net_nonrel_leaders_within2 | 0.00367 | -0.00027 | L | nonrel | leaders_within2 |
| net_rel_reach2 | 0.00316 | 0.00002 | O | rel | reach2 |
| net_keroricego_leaders_within2 | 0.00315 | -0.00017 | L | keroricego | leaders_within2 |
| net_rel_leaders_within2 | 0.00309 | 0.00043 | L | rel | leaders_within2 |
| net_keroricecome_leaders_within3 | 0.00303 | 0.00037 | L | keroricecome | leaders_within3 |
| net_lendmoney_eigenvector | 0.00301 | -0.00076 | O | lendmoney | eigenvector |
| net_borrowmoney_leaders_within2 | 0.00280 | -0.00018 | L | borrowmoney | leaders_within2 |
| hh_latrine_OWNED | 0.00277 | -0.00015 | C | (not a channel) | hh_latrine_OWNED |
| net_visitcome_clustering | 0.00275 | -0.00021 | O | visitcome | clustering |
| net_lendmoney_betweenness | 0.00273 | 0.00047 | O | lendmoney | betweenness |
| net_helpdecision_leaders_within3 | 0.00273 | 0.00067 | L | helpdecision | leaders_within3 |
| net_helpdecision_leaders_within2 | 0.00267 | 0.00065 | L | helpdecision | leaders_within2 |
| hh_religion_HINDUISM | 0.00267 | 0.00009 | C | (not a channel) | hh_religion_HINDUISM |
| net_visitgo_leader_share_nbrs | 0.00263 | 0.00011 | L | visitgo | leader_share_nbrs |
| net_rel_avg_nbr_degree | 0.00262 | -0.00024 | O | rel | avg_nbr_degree |
| net_visitcome_degree | 0.00258 | 0.00076 | O | visitcome | degree |
| caste_from_individual | 0.00255 | 0.00077 | C | (not a channel) | caste_from_individual |
| net_visitcome_reach2 | 0.00244 | 0.00097 | O | visitcome | reach2 |
| net_lendmoney_degree | 0.00229 | 0.00006 | O | lendmoney | degree |
| net_keroricecome_leaders_within2 | 0.00227 | 0.00029 | L | keroricecome | leaders_within2 |
| net_keroricecome_clustering | 0.00217 | -0.00009 | O | keroricecome | clustering |
| net_lendmoney_clustering | 0.00210 | 0.00042 | O | lendmoney | clustering |
| net_lendmoney_leader_dist_2 | 0.00209 | -0.00002 | L | lendmoney | leader_dist_2 |
| net_lendmoney_reach2 | 0.00194 | 0.00026 | O | lendmoney | reach2 |
| net_visitgo_reach2 | 0.00187 | 0.00067 | O | visitgo | reach2 |
| net_lendmoney_leader_share_nbrs | 0.00184 | -0.00006 | L | lendmoney | leader_share_nbrs |
| net_rel_leaders_within3 | 0.00174 | 0.00027 | L | rel | leaders_within3 |
| net_medic_reach2 | 0.00168 | 0.00048 | O | medic | reach2 |
| net_borrowmoney_avg_nbr_degree | 0.00167 | 0.00034 | O | borrowmoney | avg_nbr_degree |
| net_giveadvice_leaders_within2 | 0.00166 | 0.00018 | L | giveadvice | leaders_within2 |
| net_lendmoney_leaders_within2 | 0.00164 | -0.00003 | L | lendmoney | leaders_within2 |
| net_helpdecision_eigenvector | 0.00164 | 0.00040 | O | helpdecision | eigenvector |
| net_rel_degree | 0.00159 | 0.00030 | O | rel | degree |
| net_templecompany_betweenness | 0.00158 | -0.00012 | O | templecompany | betweenness |
| hh_ownrent_OWNED | 0.00157 | 0.00011 | C | (not a channel) | hh_ownrent_OWNED |
| net_visitcome_kcore | 0.00155 | 0.00052 | O | visitcome | kcore |
| net_keroricego_avg_nbr_degree | 0.00152 | 0.00014 | O | keroricego | avg_nbr_degree |
| net_giveadvice_clustering | 0.00149 | -0.00022 | O | giveadvice | clustering |
| net_helpdecision_reach2 | 0.00148 | 0.00030 | O | helpdecision | reach2 |
| net_medic_eigenvector | 0.00147 | 0.00021 | O | medic | eigenvector |
| net_giveadvice_kcore | 0.00145 | -0.00007 | O | giveadvice | kcore |
| net_giveadvice_reach2 | 0.00143 | 0.00029 | O | giveadvice | reach2 |
| net_medic_avg_nbr_degree | 0.00136 | -0.00010 | O | medic | avg_nbr_degree |
| net_borrowmoney_kcore | 0.00136 | -0.00022 | O | borrowmoney | kcore |
| hh_latrine_NONE | 0.00133 | 0.00017 | C | (not a channel) | hh_latrine_NONE |
| net_medic_clustering | 0.00132 | -0.00002 | O | medic | clustering |
| net_medic_leaders_within3 | 0.00126 | 0.00016 | L | medic | leaders_within3 |
| net_visitgo_leaders_within2 | 0.00118 | 0.00005 | L | visitgo | leaders_within2 |
| net_templecompany_reach2 | 0.00117 | 0.00017 | O | templecompany | reach2 |
| hh_ownrent_GIVEN_BY_GOVERNMENT | 0.00113 | 0.00006 | C | (not a channel) | hh_ownrent_GIVEN_BY_GOVERNMENT |
| net_rel_leaders_within1 | 0.00111 | 0.00000 | L | rel | leaders_within1 |
| net_keroricego_degree | 0.00109 | -0.00005 | O | keroricego | degree |
| net_visitcome_leader_share_nbrs | 0.00102 | -0.00021 | L | visitcome | leader_share_nbrs |
| net_keroricecome_leader_share_nbrs | 0.00100 | -0.00006 | L | keroricecome | leader_share_nbrs |
| net_keroricego_clustering | 0.00100 | -0.00005 | O | keroricego | clustering |
| hh_caste_MINORITY | 0.00100 | -0.00054 | C | (not a channel) | hh_caste_MINORITY |
| net_visitgo_leaders_within1 | 0.00099 | 0.00008 | L | visitgo | leaders_within1 |
| net_visitcome_leader_dist_2 | 0.00099 | 0.00013 | L | visitcome | leader_dist_2 |
| hh_beds | 0.00099 | -0.00009 | C | (not a channel) | hh_beds |
| net_nonrel_degree | 0.00092 | -0.00004 | O | nonrel | degree |
| hh_rooms | 0.00091 | -0.00004 | C | (not a channel) | hh_rooms |
| net_templecompany_eigenvector | 0.00091 | -0.00026 | O | templecompany | eigenvector |
| net_keroricego_leaders_within1 | 0.00087 | -0.00011 | L | keroricego | leaders_within1 |
| net_medic_kcore | 0.00083 | -0.00028 | O | medic | kcore |
| net_keroricego_leader_dist_2 | 0.00082 | 0.00002 | L | keroricego | leader_dist_2 |
| net_giveadvice_leaders_within3 | 0.00081 | 0.00045 | L | giveadvice | leaders_within3 |
| net_medic_leader_share_nbrs | 0.00080 | 0.00007 | L | medic | leader_share_nbrs |
| net_helpdecision_degree | 0.00077 | 0.00028 | O | helpdecision | degree |
| net_keroricego_kcore | 0.00075 | -0.00014 | O | keroricego | kcore |
| net_helpdecision_clustering | 0.00075 | -0.00007 | O | helpdecision | clustering |
| net_rel_leader_dist_1 | 0.00067 | 0.00004 | L | rel | leader_dist_1 |
| net_helpdecision_leaders_within1 | 0.00062 | 0.00004 | L | helpdecision | leaders_within1 |
| net_visitgo_degree | 0.00062 | -0.00001 | O | visitgo | degree |
| net_borrowmoney_clustering | 0.00061 | 0.00010 | O | borrowmoney | clustering |
| net_giveadvice_leader_share_nbrs | 0.00057 | 0.00011 | L | giveadvice | leader_share_nbrs |
| net_borrowmoney_leader_share_nbrs | 0.00054 | -0.00000 | L | borrowmoney | leader_share_nbrs |
| net_rel_leader_dist_2 | 0.00053 | 0.00008 | L | rel | leader_dist_2 |
| net_rel_clustering | 0.00053 | 0.00005 | O | rel | clustering |
| net_keroricecome_kcore | 0.00049 | -0.00019 | O | keroricecome | kcore |
| net_borrowmoney_leaders_within1 | 0.00041 | 0.00003 | L | borrowmoney | leaders_within1 |
| net_visitgo_leader_dist_1 | 0.00037 | 0.00008 | L | visitgo | leader_dist_1 |
| hh_caste_ST | 0.00035 | 0.00002 | C | (not a channel) | hh_caste_ST |
| net_visitcome_leaders_within1 | 0.00034 | 0.00000 | L | visitcome | leaders_within1 |
| hh_religion_ISLAM | 0.00033 | -0.00006 | C | (not a channel) | hh_religion_ISLAM |
| net_rel_leader_dist_3plus | 0.00032 | 0.00010 | L | rel | leader_dist_3plus |
| net_medic_degree | 0.00031 | 0.00004 | O | medic | degree |
| net_helpdecision_leader_dist_1 | 0.00026 | -0.00005 | L | helpdecision | leader_dist_1 |
| hh_ownrent_RENTED | 0.00025 | -0.00005 | C | (not a channel) | hh_ownrent_RENTED |
| hh_roof2 | 0.00024 | 0.00000 | C | (not a channel) | hh_roof2 |
| hh_latrine_COMMON | 0.00000 | 0.00000 | C | (not a channel) | hh_latrine_COMMON |
| net_templecompany_leader_dist_3plus | 0.00000 | 0.00000 | L | templecompany | leader_dist_3plus |
| net_visitcome_leader_dist_none | 0.00000 | 0.00000 | L | visitcome | leader_dist_none |
| net_templecompany_leader_dist_2 | 0.00000 | 0.00000 | L | templecompany | leader_dist_2 |
| net_templecompany_kcore | 0.00000 | 0.00000 | O | templecompany | kcore |
| hh_electricity_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_electricity_UNKNOWN |
| net_templecompany_leader_dist_1 | 0.00000 | 0.00000 | L | templecompany | leader_dist_1 |
| net_templecompany_leaders_within2 | 0.00000 | 0.00000 | L | templecompany | leaders_within2 |
| net_templecompany_leader_dist_none | 0.00000 | 0.00000 | L | templecompany | leader_dist_none |
| hh_electricity_NO | 0.00000 | 0.00000 | C | (not a channel) | hh_electricity_NO |
| net_visitcome_leader_dist_1 | 0.00000 | 0.00000 | L | visitcome | leader_dist_1 |
| hh_ownrent_LEASED | 0.00000 | 0.00000 | C | (not a channel) | hh_ownrent_LEASED |
| net_visitgo_leader_dist_2 | 0.00000 | 0.00000 | L | visitgo | leader_dist_2 |
| net_templecompany_degree | 0.00000 | 0.00000 | O | templecompany | degree |
| net_visitgo_leader_dist_3plus | 0.00000 | 0.00000 | L | visitgo | leader_dist_3plus |
| net_visitgo_kcore | 0.00000 | 0.00000 | O | visitgo | kcore |
| net_visitgo_leader_dist_none | 0.00000 | 0.00000 | L | visitgo | leader_dist_none |
| hh_latrine_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_latrine_UNKNOWN |
| hh_ownrent_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_ownrent_UNKNOWN |
| hh_religion_CHRISTIANITY | 0.00000 | 0.00000 | C | (not a channel) | hh_religion_CHRISTIANITY |
| hh_caste_UNKNOWN | 0.00000 | 0.00000 | C | (not a channel) | hh_caste_UNKNOWN |
| net_templecompany_leaders_within3 | 0.00000 | 0.00000 | L | templecompany | leaders_within3 |
| net_visitcome_leader_dist_3plus | 0.00000 | 0.00000 | L | visitcome | leader_dist_3plus |
| net_templecompany_leaders_within1 | 0.00000 | 0.00000 | L | templecompany | leaders_within1 |
| net_templecompany_leader_share_nbrs | 0.00000 | 0.00000 | L | templecompany | leader_share_nbrs |
| hh_ownrent_OWNED_BUT_SHARED | 0.00000 | 0.00000 | C | (not a channel) | hh_ownrent_OWNED_BUT_SHARED |
| net_nonrel_leader_dist_3plus | 0.00000 | 0.00000 | L | nonrel | leader_dist_3plus |
| net_templecompany_clustering | 0.00000 | 0.00000 | O | templecompany | clustering |
| net_giveadvice_leader_dist_3plus | 0.00000 | 0.00000 | L | giveadvice | leader_dist_3plus |
| net_lendmoney_leaders_within1 | 0.00000 | 0.00000 | L | lendmoney | leaders_within1 |
| net_lendmoney_leader_dist_none | 0.00000 | 0.00000 | L | lendmoney | leader_dist_none |
| net_lendmoney_leader_dist_3plus | 0.00000 | 0.00000 | L | lendmoney | leader_dist_3plus |
| net_lendmoney_leader_dist_1 | 0.00000 | 0.00000 | L | lendmoney | leader_dist_1 |
| net_lendmoney_kcore | 0.00000 | 0.00000 | O | lendmoney | kcore |
| net_giveadvice_leaders_within1 | 0.00000 | 0.00000 | L | giveadvice | leaders_within1 |
| net_keroricego_leader_dist_none | 0.00000 | 0.00000 | L | keroricego | leader_dist_none |
| net_keroricego_leader_dist_3plus | 0.00000 | 0.00000 | L | keroricego | leader_dist_3plus |
| net_keroricego_leader_dist_1 | 0.00000 | 0.00000 | L | keroricego | leader_dist_1 |
| net_helpdecision_kcore | 0.00000 | 0.00000 | O | helpdecision | kcore |
| net_helpdecision_leader_dist_2 | 0.00000 | 0.00000 | L | helpdecision | leader_dist_2 |
| net_helpdecision_leader_dist_3plus | 0.00000 | 0.00000 | L | helpdecision | leader_dist_3plus |
| net_keroricecome_leaders_within1 | 0.00000 | 0.00000 | L | keroricecome | leaders_within1 |
| net_keroricecome_leader_dist_none | 0.00000 | 0.00000 | L | keroricecome | leader_dist_none |
| net_keroricecome_leader_dist_3plus | 0.00000 | 0.00000 | L | keroricecome | leader_dist_3plus |
| net_keroricecome_leader_dist_2 | 0.00000 | 0.00000 | L | keroricecome | leader_dist_2 |
| net_keroricecome_leader_dist_1 | 0.00000 | 0.00000 | L | keroricecome | leader_dist_1 |
| net_helpdecision_leader_dist_none | 0.00000 | 0.00000 | L | helpdecision | leader_dist_none |
| net_keroricecome_degree | 0.00000 | 0.00000 | O | keroricecome | degree |
| net_giveadvice_leader_dist_none | 0.00000 | 0.00000 | L | giveadvice | leader_dist_none |
| net_giveadvice_leader_dist_2 | 0.00000 | 0.00000 | L | giveadvice | leader_dist_2 |
| hh_roof1 | 0.00000 | 0.00000 | C | (not a channel) | hh_roof1 |
| net_medic_leader_dist_1 | 0.00000 | 0.00000 | L | medic | leader_dist_1 |
| nbr_caste_defined | 0.00000 | 0.00000 | N | (not a channel) | nbr_caste_defined |
| net_rel_leader_dist_none | 0.00000 | 0.00000 | L | rel | leader_dist_none |
| net_rel_kcore | 0.00000 | 0.00000 | O | rel | kcore |
| nbr_has_ties | 0.00000 | 0.00000 | N | (not a channel) | nbr_has_ties |
| net_borrowmoney_degree | 0.00000 | 0.00000 | O | borrowmoney | degree |
| net_borrowmoney_leader_dist_1 | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_1 |
| net_borrowmoney_leader_dist_2 | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_2 |
| net_nonrel_leaders_within1 | 0.00000 | 0.00000 | L | nonrel | leaders_within1 |
| net_borrowmoney_leader_dist_3plus | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_3plus |
| net_nonrel_leader_dist_none | 0.00000 | 0.00000 | L | nonrel | leader_dist_none |
| net_nonrel_leader_dist_2 | 0.00000 | 0.00000 | L | nonrel | leader_dist_2 |
| net_nonrel_leader_dist_1 | 0.00000 | 0.00000 | L | nonrel | leader_dist_1 |
| net_borrowmoney_leader_dist_none | 0.00000 | 0.00000 | L | borrowmoney | leader_dist_none |
| net_giveadvice_leader_dist_1 | 0.00000 | 0.00000 | L | giveadvice | leader_dist_1 |
| net_medic_leaders_within2 | 0.00000 | 0.00000 | L | medic | leaders_within2 |
| net_medic_leaders_within1 | 0.00000 | 0.00000 | L | medic | leaders_within1 |
| net_medic_leader_dist_none | 0.00000 | 0.00000 | L | medic | leader_dist_none |
| net_medic_leader_dist_3plus | 0.00000 | 0.00000 | L | medic | leader_dist_3plus |
| net_medic_leader_dist_2 | 0.00000 | 0.00000 | L | medic | leader_dist_2 |
| surveyed | 0.00000 | 0.00000 | C | (not a channel) | surveyed |
