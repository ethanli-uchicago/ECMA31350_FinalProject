Share of the 5 folds in which each feature was kept, full set, comparison sample (8,441 non-leaders). Features never kept by any model are omitted.

| selected | Lasso (CV) | Lasso (1-SE) | Relaxed lasso | Plug-in lasso | Plug-in post-lasso | Elastic net | block | channel | measure |
|---|---|---|---|---|---|---|---|---|---|
| hh_beds | 1.00 | 0.00 | 1.00 | 0.40 | 0.40 | 1.00 | C | (not a channel) | hh_beds |
| hh_caste_GENERAL | 1.00 | 0.80 | 1.00 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_caste_GENERAL |
| hh_caste_OBC | 1.00 | 0.60 | 1.00 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_caste_OBC |
| hh_electricity_YES_GOVERNMENT | 1.00 | 0.60 | 1.00 | 0.80 | 0.80 | 1.00 | C | (not a channel) | hh_electricity_YES_GOVERNMENT |
| hh_electricity_YES_PRIVATE | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_electricity_YES_PRIVATE |
| hh_latrine_NONE | 1.00 | 0.80 | 1.00 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_latrine_NONE |
| hh_religion_HINDUISM | 1.00 | 0.80 | 1.00 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_religion_HINDUISM |
| nbr_mean_beds | 1.00 | 0.20 | 1.00 | 0.40 | 0.40 | 1.00 | N | (not a channel) | nbr_mean_beds |
| nbr_mean_rooms | 1.00 | 0.20 | 1.00 | 1.00 | 1.00 | 1.00 | N | (not a channel) | nbr_mean_rooms |
| nbr_share_private_elec | 1.00 | 0.60 | 1.00 | 1.00 | 1.00 | 1.00 | N | (not a channel) | nbr_share_private_elec |
| net_lendmoney_leader_dist_none | 1.00 | 0.00 | 1.00 | 0.80 | 0.80 | 1.00 | L | lendmoney | leader_dist_none |
| net_medic_harmonic_closeness | 1.00 | 0.00 | 1.00 | 0.60 | 0.60 | 1.00 | O | medic | harmonic_closeness |
| hh_caste_UNKNOWN | 0.80 | 0.00 | 0.80 | 0.00 | 0.00 | 1.00 | C | (not a channel) | hh_caste_UNKNOWN |
| net_keroricecome_leader_share_nbrs | 0.80 | 0.00 | 0.80 | 0.00 | 0.00 | 1.00 | L | keroricecome | leader_share_nbrs |
| net_rel_eigenvector | 0.80 | 0.00 | 0.80 | 0.20 | 0.20 | 1.00 | O | rel | eigenvector |
| net_visitgo_leader_dist_none | 0.80 | 0.20 | 0.80 | 0.80 | 0.80 | 1.00 | L | visitgo | leader_dist_none |
| hh_roof2 | 0.60 | 0.00 | 0.40 | 0.00 | 0.00 | 1.00 | C | (not a channel) | hh_roof2 |
| nbr_same_electricity | 0.60 | 0.00 | 0.60 | 0.20 | 0.20 | 1.00 | N | (not a channel) | nbr_same_electricity |
| net_keroricecome_leader_dist_none | 0.60 | 0.20 | 0.60 | 0.60 | 0.60 | 1.00 | L | keroricecome | leader_dist_none |
| net_medic_betweenness | 0.60 | 0.20 | 0.60 | 0.60 | 0.60 | 1.00 | O | medic | betweenness |
| net_nonrel_leader_dist_none | 0.60 | 0.00 | 0.60 | 0.80 | 0.80 | 1.00 | L | nonrel | leader_dist_none |
| net_nonrel_betweenness | 0.40 | 0.20 | 0.40 | 0.20 | 0.20 | 1.00 | O | nonrel | betweenness |
| hh_religion_CHRISTIANITY | 0.80 | 0.00 | 0.80 | 0.20 | 0.20 | 0.80 | C | (not a channel) | hh_religion_CHRISTIANITY |
| net_giveadvice_eigenvector | 0.80 | 0.00 | 0.80 | 0.60 | 0.60 | 0.80 | O | giveadvice | eigenvector |
| net_visitcome_eigenvector | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | 0.80 | O | visitcome | eigenvector |
| net_visitcome_leaders_within2 | 0.80 | 0.00 | 0.80 | 0.00 | 0.00 | 0.80 | L | visitcome | leaders_within2 |
| net_visitgo_leader_dist_3plus | 0.80 | 0.00 | 0.80 | 0.20 | 0.20 | 0.80 | L | visitgo | leader_dist_3plus |
| hh_ownrent_GIVEN_BY_GOVERNMENT | 0.60 | 0.00 | 0.40 | 0.00 | 0.00 | 0.80 | C | (not a channel) | hh_ownrent_GIVEN_BY_GOVERNMENT |
| hh_roof5 | 0.60 | 0.00 | 0.60 | 0.60 | 0.60 | 0.80 | C | (not a channel) | hh_roof5 |
| nbr_same_roof | 0.60 | 0.00 | 0.60 | 0.00 | 0.00 | 0.80 | N | (not a channel) | nbr_same_roof |
| net_giveadvice_harmonic_closeness | 0.60 | 0.40 | 0.60 | 0.60 | 0.60 | 0.80 | O | giveadvice | harmonic_closeness |
| net_giveadvice_kcore | 0.60 | 0.00 | 0.60 | 0.20 | 0.20 | 0.80 | O | giveadvice | kcore |
| net_helpdecision_reach2 | 0.60 | 0.00 | 0.60 | 0.00 | 0.00 | 0.80 | O | helpdecision | reach2 |
| net_keroricecome_harmonic_closeness | 0.60 | 0.40 | 0.60 | 0.60 | 0.60 | 0.80 | O | keroricecome | harmonic_closeness |
| net_nonrel_leader_dist_3plus | 0.60 | 0.00 | 0.60 | 0.00 | 0.00 | 0.80 | L | nonrel | leader_dist_3plus |
| net_rel_harmonic_closeness | 0.60 | 0.40 | 0.60 | 0.80 | 0.80 | 0.80 | O | rel | harmonic_closeness |
| net_visitgo_eigenvector | 0.60 | 0.20 | 0.60 | 0.60 | 0.60 | 0.80 | O | visitgo | eigenvector |
| hh_latrine_OWNED | 0.40 | 0.00 | 0.40 | 0.20 | 0.20 | 0.80 | C | (not a channel) | hh_latrine_OWNED |
| net_borrowmoney_leaders_within2 | 0.40 | 0.00 | 0.40 | 0.00 | 0.00 | 0.80 | L | borrowmoney | leaders_within2 |
| net_giveadvice_betweenness | 0.40 | 0.20 | 0.40 | 0.20 | 0.20 | 0.80 | O | giveadvice | betweenness |
| net_helpdecision_avg_nbr_degree | 0.40 | 0.00 | 0.40 | 0.00 | 0.00 | 0.80 | O | helpdecision | avg_nbr_degree |
| net_lendmoney_harmonic_closeness | 0.40 | 0.40 | 0.40 | 0.20 | 0.20 | 0.80 | O | lendmoney | harmonic_closeness |
| net_nonrel_harmonic_closeness | 0.40 | 0.20 | 0.40 | 0.40 | 0.40 | 0.80 | O | nonrel | harmonic_closeness |
| hh_caste_SC | 0.20 | 0.60 | 0.20 | 0.60 | 0.60 | 0.80 | C | (not a channel) | hh_caste_SC |
| net_keroricego_leaders_within3 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.80 | L | keroricego | leaders_within3 |
| net_medic_leader_dist_none | 0.20 | 0.00 | 0.20 | 0.20 | 0.20 | 0.80 | L | medic | leader_dist_none |
| net_nonrel_leaders_within2 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | L | nonrel | leaders_within2 |
| hh_religion_ISLAM | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | C | (not a channel) | hh_religion_ISLAM |
| net_templecompany_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | O | templecompany | reach2 |
| hh_roof3 | 0.60 | 0.00 | 0.60 | 0.00 | 0.00 | 0.60 | C | (not a channel) | hh_roof3 |
| hh_roof4 | 0.40 | 0.00 | 0.40 | 0.00 | 0.00 | 0.60 | C | (not a channel) | hh_roof4 |
| net_nonrel_leader_dist_2 | 0.40 | 0.00 | 0.40 | 0.00 | 0.00 | 0.60 | L | nonrel | leader_dist_2 |
| net_visitcome_clustering | 0.40 | 0.00 | 0.40 | 0.00 | 0.00 | 0.60 | O | visitcome | clustering |
| hh_caste_MINORITY | 0.20 | 0.00 | 0.20 | 0.20 | 0.20 | 0.60 | C | (not a channel) | hh_caste_MINORITY |
| hh_electricity_UNKNOWN | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.60 | C | (not a channel) | hh_electricity_UNKNOWN |
| nbr_mean_abs_beds_diff | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.60 | N | (not a channel) | nbr_mean_abs_beds_diff |
| net_borrowmoney_reach2 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.60 | O | borrowmoney | reach2 |
| net_visitgo_harmonic_closeness | 0.00 | 0.00 | 0.00 | 0.20 | 0.20 | 0.60 | O | visitgo | harmonic_closeness |
| net_nonrel_leaders_within3 | 0.40 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | L | nonrel | leaders_within3 |
| net_rel_avg_nbr_degree | 0.40 | 0.00 | 0.40 | 0.00 | 0.00 | 0.40 | O | rel | avg_nbr_degree |
| net_borrowmoney_leader_dist_3plus | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | L | borrowmoney | leader_dist_3plus |
| net_keroricego_eigenvector | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | O | keroricego | eigenvector |
| net_keroricego_leader_share_nbrs | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | keroricego | leader_share_nbrs |
| net_rel_leader_dist_1 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | L | rel | leader_dist_1 |
| net_rel_leader_share_nbrs | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | rel | leader_share_nbrs |
| net_rel_leaders_within1 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | L | rel | leaders_within1 |
| net_visitcome_leaders_within3 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | L | visitcome | leaders_within3 |
| net_visitgo_leaders_within3 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | visitgo | leaders_within3 |
| net_helpdecision_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | helpdecision | leaders_within2 |
| net_keroricego_betweenness | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | O | keroricego | betweenness |
| net_nonrel_leaders_within1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | nonrel | leaders_within1 |
| net_visitcome_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | O | visitcome | reach2 |
| net_visitgo_leader_dist_2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | visitgo | leader_dist_2 |
| nbr_mean_abs_rooms_diff | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | N | (not a channel) | nbr_mean_abs_rooms_diff |
| net_borrowmoney_betweenness | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | O | borrowmoney | betweenness |
| net_borrowmoney_clustering | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | O | borrowmoney | clustering |
| net_borrowmoney_eigenvector | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | O | borrowmoney | eigenvector |
| net_borrowmoney_leader_dist_2 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | borrowmoney | leader_dist_2 |
| net_helpdecision_leaders_within3 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | helpdecision | leaders_within3 |
| net_keroricecome_leader_dist_3plus | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | keroricecome | leader_dist_3plus |
| net_keroricecome_leaders_within3 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | keroricecome | leaders_within3 |
| net_medic_clustering | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | O | medic | clustering |
| net_medic_leader_dist_3plus | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | medic | leader_dist_3plus |
| net_nonrel_leader_share_nbrs | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | nonrel | leader_share_nbrs |
| net_rel_leaders_within2 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | L | rel | leaders_within2 |
| net_templecompany_avg_nbr_degree | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | templecompany | avg_nbr_degree |
| net_templecompany_eigenvector | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | O | templecompany | eigenvector |
| net_templecompany_harmonic_closeness | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.20 | O | templecompany | harmonic_closeness |
| caste_from_individual | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | caste_from_individual |
| hh_caste_ST | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | hh_caste_ST |
| hh_ownrent_UNKNOWN | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | hh_ownrent_UNKNOWN |
| hh_rooms | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | hh_rooms |
| nbr_same_caste | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | N | (not a channel) | nbr_same_caste |
| net_helpdecision_degree | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | helpdecision | degree |
| net_helpdecision_eigenvector | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | helpdecision | eigenvector |
| net_helpdecision_kcore | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | helpdecision | kcore |
| net_helpdecision_leader_dist_3plus | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | helpdecision | leader_dist_3plus |
| net_helpdecision_leader_dist_none | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | helpdecision | leader_dist_none |
| net_keroricecome_betweenness | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | keroricecome | betweenness |
| net_keroricecome_eigenvector | 0.00 | 0.20 | 0.00 | 0.20 | 0.20 | 0.20 | O | keroricecome | eigenvector |
| net_keroricecome_kcore | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | keroricecome | kcore |
| net_keroricecome_leader_dist_1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | keroricecome | leader_dist_1 |
| net_keroricego_leader_dist_none | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | keroricego | leader_dist_none |
| net_lendmoney_eigenvector | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | lendmoney | eigenvector |
| net_lendmoney_leader_dist_1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | lendmoney | leader_dist_1 |
| net_lendmoney_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | lendmoney | leaders_within2 |
| net_medic_eigenvector | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | medic | eigenvector |
| net_medic_kcore | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | medic | kcore |
| net_medic_leader_dist_1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | medic | leader_dist_1 |
| net_rel_clustering | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | rel | clustering |
| net_templecompany_leader_share_nbrs | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | templecompany | leader_share_nbrs |
| net_visitcome_kcore | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | visitcome | kcore |
| net_visitcome_leader_dist_3plus | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | visitcome | leader_dist_3plus |
| net_visitcome_leader_dist_none | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | visitcome | leader_dist_none |
| net_visitgo_leader_dist_1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | visitgo | leader_dist_1 |
| net_visitgo_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | visitgo | leaders_within2 |
| net_visitgo_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | visitgo | reach2 |
| surveyed | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | surveyed |
