# class distribution (plantvillage subset)

| class                    | images |
|--------------------------|--------|
| Potato___Early_blight    | 1000   |
| Potato___Late_blight     | 1000   |
| Potato___healthy         | 152    |

healthy is quite small, training with the full healthy set overfits
the val fold. keep one fixed split across runs so the comparisons
stay apples to apples.
