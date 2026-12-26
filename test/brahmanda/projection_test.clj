(ns brahmanda.projection-test
  (:require [clojure.test :refer [deftest is testing]]
            [brahmanda.math :as m]
            [brahmanda.projection :as p]
            [brahmanda.coordinates :as c]
            [brahmanda.vector :as v]))

(deftest xyz->radec-clamps-z-at-the-poles
  (testing "z трохи понад 1 після округлення дає полюс, а не NaN"
    (let [r (p/xyz->radec {:x 0.0 :y 0.0 :z 1.0000000000000002})]
      (is (not (Double/isNaN (:dec r))))
      (is (< (Math/abs (- (:dec r) (/ Math/PI 2.0))) 1e-12))))
  (testing "z трохи нижче -1 дає південний полюс"
    (let [r (p/xyz->radec {:x 0.0 :y 0.0 :z -1.0000000000000002})]
      (is (< (Math/abs (+ (:dec r) (/ Math/PI 2.0))) 1e-12))))
  (testing "звичайний вектор рахується як раніше"
    (let [r (p/xyz->radec {:x 1.0 :y 0.0 :z 0.0})]
      (is (zero? (:ra r)))
      (is (zero? (:dec r)))))
  (testing "копія в brahmanda.coordinates обмежує так само"
    (is (not (Double/isNaN (:dec (c/xyz->radec {:x 0.0 :y 0.0 :z 1.0000000000000002})))))))

(deftest stereographic-refuses-the-north-pole
  (is (thrown? clojure.lang.ExceptionInfo
               (p/stereographic {:ra 0.0 :dec (/ Math/PI 2.0)})))
  (testing "нижче полюса проєкція ще скінченна"
    (let [pt (p/stereographic {:ra 0.0 :dec 1.5})]
      (is (every? #(Double/isFinite %) [(:x pt) (:y pt)])))))

(deftest normalize-refuses-the-zero-vector
  (is (thrown? clojure.lang.ExceptionInfo (m/normalize (m/vec3 0.0 0.0 0.0))))
  (is (thrown? clojure.lang.ExceptionInfo (v/normalize {:x 0.0 :y 0.0 :z 0.0})))
  (testing "обидві копії дають однаковий результат на звичайному векторі"
    (let [a (m/normalize (m/vec3 3.0 0.0 4.0))
          b (v/normalize {:x 3.0 :y 0.0 :z 4.0})]
      (is (< (Math/abs (- (:x a) (:x b))) 1e-12))
      (is (< (Math/abs (- (:z a) (:z b))) 1e-12))
      (is (< (Math/abs (- (:x a) 0.6)) 1e-12)))))
