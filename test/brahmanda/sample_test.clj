(ns brahmanda.sample-test
  (:require [clojure.test :refer [deftest is testing]]
            [brahmanda.sample :as sample]))

(deftest sample-generates-points
  (testing "sample повертає n точок проєкції"
    (let [pts (sample/sample 8)]
      (is (= 8 (count pts)))
      (is (every? #(and (number? (:x %)) (number? (:y %))) pts))))
  (testing "перша точка (t = 0): ra = 0, dec = 0, r = pi/2"
    (let [[pt] (sample/sample 1)]
      (is (< (Math/abs (- (:x pt) (/ Math/PI 2.0))) 1e-12))
      (is (< (Math/abs (:y pt)) 1e-12)))))
