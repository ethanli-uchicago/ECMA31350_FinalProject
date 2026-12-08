Share of the 5 folds in which each feature was kept, full set, main sample (3,800 surveyed non-leaders). Features never kept by any model are omitted.

| selected | Lasso (CV) | Lasso (1-SE) | Relaxed lasso | Plug-in lasso | Plug-in post-lasso | Elastic net | block | channel | measure |
|---|---|---|---|---|---|---|---|---|---|
| hh_caste_GENERAL | 1.00 | 0.00 | 0.80 | 0.80 | 0.80 | 1.00 | C | (not a channel) | hh_caste_GENERAL |
| hh_caste_SC | 1.00 | 0.20 | 0.80 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_caste_SC |
| hh_electricity_YES_PRIVATE | 1.00 | 0.20 | 1.00 | 1.00 | 1.00 | 1.00 | C | (not a channel) | hh_electricity_YES_PRIVATE |
| nbr_mean_rooms | 1.00 | 0.00 | 1.00 | 1.00 | 1.00 | 1.00 | N | (not a channel) | nbr_mean_rooms |
| nbr_share_private_elec | 1.00 | 0.20 | 1.00 | 1.00 | 1.00 | 1.00 | N | (not a channel) | nbr_share_private_elec |
| hh_roof5 | 0.80 | 0.00 | 0.60 | 0.40 | 0.40 | 1.00 | C | (not a channel) | hh_roof5 |
| net_rel_eigenvector | 0.80 | 0.00 | 0.20 | 0.20 | 0.20 | 1.00 | O | rel | eigenvector |
| net_visitgo_avg_nbr_degree | 0.80 | 0.00 | 0.40 | 0.60 | 0.60 | 1.00 | O | visitgo | avg_nbr_degree |
| net_medic_betweenness | 0.60 | 0.00 | 0.40 | 0.40 | 0.40 | 1.00 | O | medic | betweenness |
| net_nonrel_leaders_within3 | 0.60 | 0.00 | 0.40 | 0.40 | 0.40 | 1.00 | L | nonrel | leaders_within3 |
| hh_caste_MINORITY | 0.40 | 0.00 | 0.40 | 0.40 | 0.40 | 1.00 | C | (not a channel) | hh_caste_MINORITY |
| nbr_mean_abs_rooms_diff | 0.40 | 0.00 | 0.00 | 0.20 | 0.20 | 1.00 | N | (not a channel) | nbr_mean_abs_rooms_diff |
| nbr_mean_beds | 0.40 | 0.00 | 0.20 | 0.20 | 0.20 | 1.00 | N | (not a channel) | nbr_mean_beds |
| nbr_same_electricity | 0.40 | 0.00 | 0.40 | 0.40 | 0.40 | 1.00 | N | (not a channel) | nbr_same_electricity |
| net_borrowmoney_leader_dist_3plus | 0.40 | 0.00 | 0.20 | 0.00 | 0.00 | 1.00 | L | borrowmoney | leader_dist_3plus |
| net_nonrel_betweenness | 0.40 | 0.00 | 0.20 | 0.40 | 0.40 | 1.00 | O | nonrel | betweenness |
| hh_caste_OBC | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | C | (not a channel) | hh_caste_OBC |
| hh_electricity_YES_GOVERNMENT | 0.20 | 0.00 | 0.00 | 0.20 | 0.20 | 1.00 | C | (not a channel) | hh_electricity_YES_GOVERNMENT |
| hh_religion_HINDUISM | 0.80 | 0.00 | 0.40 | 0.80 | 0.80 | 0.80 | C | (not a channel) | hh_religion_HINDUISM |
| net_visitcome_eigenvector | 0.80 | 0.00 | 0.60 | 0.80 | 0.80 | 0.80 | O | visitcome | eigenvector |
| net_nonrel_avg_nbr_degree | 0.40 | 0.00 | 0.40 | 0.40 | 0.40 | 0.80 | O | nonrel | avg_nbr_degree |
| hh_electricity_UNKNOWN | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | C | (not a channel) | hh_electricity_UNKNOWN |
| nbr_same_religion | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | N | (not a channel) | nbr_same_religion |
| net_giveadvice_kcore | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | O | giveadvice | kcore |
| net_nonrel_clustering | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | O | nonrel | clustering |
| net_visitgo_eigenvector | 0.20 | 0.00 | 0.20 | 0.20 | 0.20 | 0.80 | O | visitgo | eigenvector |
| hh_latrine_OWNED | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | C | (not a channel) | hh_latrine_OWNED |
| hh_religion_ISLAM | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | C | (not a channel) | hh_religion_ISLAM |
| net_keroricego_leaders_within3 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | L | keroricego | leaders_within3 |
| net_medic_harmonic_closeness | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | O | medic | harmonic_closeness |
| net_rel_leader_dist_none | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.80 | L | rel | leader_dist_none |
| hh_roof4 | 0.40 | 0.00 | 0.20 | 0.20 | 0.20 | 0.60 | C | (not a channel) | hh_roof4 |
| nbr_mean_abs_beds_diff | 0.40 | 0.00 | 0.20 | 0.00 | 0.00 | 0.60 | N | (not a channel) | nbr_mean_abs_beds_diff |
| net_giveadvice_betweenness | 0.40 | 0.00 | 0.00 | 0.40 | 0.40 | 0.60 | O | giveadvice | betweenness |
| net_giveadvice_eigenvector | 0.40 | 0.00 | 0.20 | 0.20 | 0.20 | 0.60 | O | giveadvice | eigenvector |
| net_giveadvice_harmonic_closeness | 0.40 | 0.00 | 0.40 | 0.60 | 0.60 | 0.60 | O | giveadvice | harmonic_closeness |
| hh_latrine_NONE | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | C | (not a channel) | hh_latrine_NONE |
| hh_religion_CHRISTIANITY | 0.20 | 0.00 | 0.20 | 0.20 | 0.20 | 0.60 | C | (not a channel) | hh_religion_CHRISTIANITY |
| net_helpdecision_avg_nbr_degree | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | O | helpdecision | avg_nbr_degree |
| net_nonrel_leader_dist_1 | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.60 | L | nonrel | leader_dist_1 |
| hh_roof3 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | C | (not a channel) | hh_roof3 |
| net_keroricecome_eigenvector | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | O | keroricecome | eigenvector |
| net_keroricego_eigenvector | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | O | keroricego | eigenvector |
| net_keroricego_leader_dist_none | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | L | keroricego | leader_dist_none |
| net_nonrel_leader_dist_2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | L | nonrel | leader_dist_2 |
| net_rel_leader_dist_1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | L | rel | leader_dist_1 |
| net_rel_leader_share_nbrs | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | L | rel | leader_share_nbrs |
| net_templecompany_avg_nbr_degree | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | O | templecompany | avg_nbr_degree |
| net_visitcome_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | L | visitcome | leaders_within2 |
| net_visitgo_leaders_within3 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | L | visitgo | leaders_within3 |
| net_keroricego_leader_share_nbrs | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | keroricego | leader_share_nbrs |
| net_templecompany_harmonic_closeness | 0.20 | 0.00 | 0.20 | 0.00 | 0.00 | 0.40 | O | templecompany | harmonic_closeness |
| hh_ownrent_GIVEN_BY_GOVERNMENT | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | C | (not a channel) | hh_ownrent_GIVEN_BY_GOVERNMENT |
| hh_ownrent_OWNED | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | C | (not a channel) | hh_ownrent_OWNED |
| hh_rooms | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | C | (not a channel) | hh_rooms |
| net_borrowmoney_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | borrowmoney | leaders_within2 |
| net_borrowmoney_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | O | borrowmoney | reach2 |
| net_giveadvice_leader_dist_none | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | giveadvice | leader_dist_none |
| net_keroricecome_leaders_within3 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | keroricecome | leaders_within3 |
| net_keroricego_betweenness | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | O | keroricego | betweenness |
| net_rel_leaders_within1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | rel | leaders_within1 |
| net_templecompany_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | O | templecompany | reach2 |
| net_visitgo_clustering | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | O | visitgo | clustering |
| net_visitgo_leader_dist_1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | visitgo | leader_dist_1 |
| net_visitgo_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.40 | L | visitgo | leaders_within2 |
| net_nonrel_kcore | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | nonrel | kcore |
| net_visitcome_leaders_within3 | 0.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | visitcome | leaders_within3 |
| hh_beds | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | hh_beds |
| hh_latrine_COMMON | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | hh_latrine_COMMON |
| hh_roof1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | C | (not a channel) | hh_roof1 |
| nbr_caste_defined | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | N | (not a channel) | nbr_caste_defined |
| nbr_same_caste | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | N | (not a channel) | nbr_same_caste |
| nbr_same_roof | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | N | (not a channel) | nbr_same_roof |
| net_borrowmoney_eigenvector | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | borrowmoney | eigenvector |
| net_borrowmoney_leader_dist_2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | borrowmoney | leader_dist_2 |
| net_borrowmoney_leaders_within3 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | borrowmoney | leaders_within3 |
| net_giveadvice_leader_dist_3plus | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | giveadvice | leader_dist_3plus |
| net_helpdecision_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | helpdecision | reach2 |
| net_keroricecome_betweenness | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | keroricecome | betweenness |
| net_keroricego_avg_nbr_degree | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | keroricego | avg_nbr_degree |
| net_keroricego_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | keroricego | reach2 |
| net_lendmoney_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | lendmoney | leaders_within2 |
| net_lendmoney_leaders_within3 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | lendmoney | leaders_within3 |
| net_nonrel_leader_share_nbrs | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | nonrel | leader_share_nbrs |
| net_nonrel_leaders_within1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | nonrel | leaders_within1 |
| net_nonrel_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | nonrel | leaders_within2 |
| net_nonrel_reach2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | nonrel | reach2 |
| net_rel_avg_nbr_degree | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | rel | avg_nbr_degree |
| net_rel_harmonic_closeness | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | O | rel | harmonic_closeness |
| net_rel_leaders_within2 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | rel | leaders_within2 |
| net_templecompany_leader_dist_3plus | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | templecompany | leader_dist_3plus |
| net_visitcome_leader_dist_3plus | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | L | visitcome | leader_dist_3plus |
