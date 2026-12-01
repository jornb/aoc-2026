
import Std.Data.HashMap
open Std

def parse (s : String) : List Int :=
  (s.splitOn "\r\n").filterMap String.toInt?

def counts (xs : List Int) : HashMap Int Nat :=
  xs.foldl (fun m x => m.insert x (m.getD x 0 + 1)) {}

def solve1 (xs : List Int) : Int :=
  let byFreq := (counts xs).toArray.qsort (fun a b => a.2 > b.2)
  (byFreq.toList.take 3).foldl (fun acc (n, _) => acc * n) 1

def solve2 (xs : List Int) : Int :=
  let byFreq := (counts xs).toArray.qsort (fun a b => a.2 < b.2)
  (byFreq.toList.take 3).foldl (fun acc (n, _) => acc * n) 1

def main : IO Unit := do
  let input ← IO.FS.readFile "input.txt"
  IO.println s!"Part 1: {solve1 (parse input)}"
  IO.println s!"Part 2: {solve2 (parse input)}"

-- Bonus: Formal proof of counts()
theorem counts_aux (xs : List Int) (x : Int) :
  (counts xs).getD x 0 == xs.count x := by

  -- Proof by induction that foldl over xs leads to a map of counts
  have counts_aux (xs : List Int) (m : HashMap Int Nat) (x : Int) :
    (xs.foldl (fun m y => m.insert y (m.getD y 0 + 1)) m).getD x 0 = m.getD x 0 + xs.count x := by
      induction xs generalizing m with
      | nil => simp
      | cons y ys ih =>
        simp only [List.foldl_cons]
        rw [ih]
        by_cases h : y = x
        · subst h; simp; omega
        · simp [HashMap.getD_insert, h]

  simp [counts, counts_aux]

#eval main
