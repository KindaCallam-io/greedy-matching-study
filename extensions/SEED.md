# Why the 14-vertex seed does not suffice

The maximal stable sets of the line graph of the seed are the maximal matchings of the underlying nine-vertex graph. There are 42. Their incidence matrix has rational rank 14. Appending the column of ones increases rank to 15. Thus the equations assigning every maximal stable set total weight one are inconsistent even for signed real weights.

An exact certificate uses the following matching rows and coefficients. Each indicated matching is maximal. The linear combination is zero in every edge coordinate, while the coefficients sum to one.

| Matching edges | Coefficient |
|---|---:|
| 12, 34, 56, 78 | −2 |
| 12, 34, 67, 89 | 1 |
| 12, 37, 45, 89 | −1 |
| 12, 37, 49, 56 | 1 |
| 12, 37, 49, 58 | −1 |
| 12, 37, 56, 89 | 1 |
| 12, 45, 67, 89 | −2 |
| 12, 45, 78 | 3 |
| 16, 23, 45, 78 | −1 |
| 16, 34, 58 | 1 |
| 23, 45, 67, 89 | 1 |

For example, 91 denotes the edge joining 9 and 1. To check maximality, verify that each unused edge touches a displayed edge of the row. Multiplying the proposed normalization equations by the displayed coefficients and adding would yield zero equal to one. This observation arose in the internal AI review.
