(ns brahmanda.coordinates)

(defn xyz->radec

  [{:keys [x y z]}]

  ;; та сама межа, що й у brahmanda.projection/xyz->radec: z поза [-1, 1]
  ;; давав би NaN у Math/asin
  (let [z (max -1.0 (min 1.0 z))

        ra (Math/atan2 y x)

        dec (Math/asin z)]

    {:ra ra
     :dec dec}))
