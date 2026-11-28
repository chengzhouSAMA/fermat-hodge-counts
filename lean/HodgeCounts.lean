/-
  HodgeCounts.lean — machine-checked counts for Fermat hypersurfaces.

  Griffiths' residue theorem identifies H^{n-q,q}_prim(X_m^n) with the degree
  d = (q+1)m - (n+2) part of the Jacobian ring C[x]/(x_i^{m-1}). Each monomial
  is a weight vector for G = (Z/m)^{n+1}/(diagonal); the weight is the tuple
  a_i = b_i + 1 in [1, m-1] with sum (q+1)m, and within one graded piece the
  weight determines the monomial. Hence the number of one-dimensional
  G-eigenspaces in H^{n-q,q}_prim equals the number of tuples in [1,m-1]^{n+2}
  with sum (q+1)m.

  S_{n+2} permutes the coordinates of X_m^n, so it permutes those eigenspaces;
  the orbits are the multisets of the same size and sum. This file certifies,
  for the cases used in the notes:

    * the number of one-dimensional eigenspaces (countTuple),
    * the number of S-orbit types (allMultisets),
    * the identity  sum over types of the orbit size = total  (orbit_partition).

  Nothing here proves the Hodge conjecture; it only certifies arithmetic.
-/

namespace HodgeCounts

/-- One dynamic-programming pass over the coordinates. -/
def stepCount (lo hi : Nat) (dp : List Nat) : List Nat :=
  (List.range dp.length).map fun s =>
    (List.range (hi + 1 - lo)).foldl
      (fun acc k =>
        let a := lo + k
        acc + (if a ≤ s then dp.getD (s - a) 0 else 0)) 0

/-- Number of `v`-tuples in `[lo,hi]` with sum `total`. -/
def countTuple (v lo hi total : Nat) : Nat :=
  let dp0 := (List.range (total + 1)).map fun s => if s = 0 then 1 else 0
  let dp := (List.range v).foldl (fun d _ => stepCount lo hi d) dp0
  dp.getD total 0

/-- All non-increasing `v`-tuples in `[1,top]` with sum `total`. -/
def allMultisets : Nat → Nat → Nat → List (List Nat)
  | 0, total, _ => if total = 0 then [[]] else []
  | v + 1, total, top =>
      (List.range (min top (total - v))).flatMap fun k =>
        let a := k + 1
        (allMultisets v (total - a) (min a top)).map fun rest => a :: rest

def countIn (x : Nat) : List Nat → Nat
  | [] => 0
  | y :: ys => (if y = x then 1 else 0) + countIn x ys

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Number of distinct permutations of a multiset. -/
def orbitSize (l : List Nat) : Nat :=
  fact l.length / ((l.eraseDups.map fun x => fact (countIn x l)).foldl (· * ·) 1)

def sumSizes (ls : List (List Nat)) : Nat := ls.foldl (fun acc l => acc + orbitSize l) 0

-- Calibration against literature.

theorem quintic_threefold_eigenspaces :
    countTuple 5 1 4 10 = 101 := by native_decide

theorem quintic_threefold_types :
    (allMultisets 5 10 4).length = 5 := by native_decide

theorem cubic_fourfold_eigenspaces :
    countTuple 6 1 2 9 = 20 := by native_decide

theorem cubic_fourfold_types :
    (allMultisets 6 9 2).length = 1 := by native_decide

theorem quintic_fourfold_eigenspaces :
    countTuple 6 1 4 15 = 580 := by native_decide

theorem quintic_fourfold_types :
    (allMultisets 6 15 4).length = 8 := by native_decide

-- The open case: the degree-44 Fermat fourfold in P^5.

theorem x44_h31_eigenspaces :
    countTuple 6 1 43 88 = 30433809 := by native_decide

theorem x44_h31_types :
    (allMultisets 6 88 43).length = 62104 := by native_decide

theorem x44_h22_eigenspaces :
    countTuple 6 1 43 132 = 80874529 := by native_decide

theorem x44_h22_types :
    (allMultisets 6 132 43).length = 148718 := by native_decide

/-- The orbit sizes of the S_6-types partition the 80,874,529 eigenspaces. -/
theorem orbit_partition :
    sumSizes (allMultisets 6 132 43) = 80874529 := by native_decide

/-- The same identity in the (3,1) piece. -/
theorem orbit_partition_h31 :
    sumSizes (allMultisets 6 88 43) = 30433809 := by native_decide

end HodgeCounts
