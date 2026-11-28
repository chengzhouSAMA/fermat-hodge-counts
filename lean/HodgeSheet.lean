/-
The stability test at the unit `u = m - 1` is exactly the middle sheet.

Setting: `X_m^n` has `N = n + 2` homogeneous coordinates; an exponent tuple
`a in [1, m-1]^N` with `sum a = k * m` has weight `k = sum a / m` and Hodge type
`(k-1, n+1-k)`.  The Hodge-class criterion asks, for every unit `u mod m`,

    sum_i floor (u * a_i / m) = page * (u - 1),      page = k.

At `u = m - 1` every floor collapses, `floor ((m-1) * a / m) = a - 1`, so the
left side is `sum a - N = k * m - N` and the test becomes

    k * m - N = k * (m - 2)      <->      2 * k = N = n + 2,

i.e. `k = n/2 + 1`: only the middle page can pass, and on it the test is
automatic.  The hypothesis `N ≤ k * m` below is exactly `sum a ≥ N`, which holds
because every coordinate is `≥ 1`.  Checked by Lean 4.36.0; the `#print axioms`
lines at the bottom list the axioms actually used.
-/

/-- `floor ((m-1) * a / m) = a - 1` for `1 <= a <= m`. -/
theorem floor_last_unit (m a : Nat) (ha1 : 1 ≤ a) (ha2 : a ≤ m) :
    ((m - 1) * a) / m = a - 1 := by
  have hleft : (m - 1) * a = m * a - a := by
    rw [Nat.sub_mul]
    simp
  have hright : m * (a - 1) = m * a - m := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one]
  have hle : (a - 1) * m ≤ (m - 1) * a := by
    rw [Nat.mul_comm (a - 1) m, hright, hleft]
    omega
  have ha_eq : a - 1 + 1 = a := Nat.sub_add_cancel ha1
  have hlt : (m - 1) * a < (a - 1 + 1) * m := by
    have hmul : 1 * a ≤ m * a := Nat.mul_le_mul_right a (by omega : 1 ≤ m)
    have hle_ma : a ≤ m * a := by simpa using hmul
    have hma : (m - 1) * a + a = m * a := by
      rw [hleft]
      exact Nat.sub_add_cancel hle_ma
    have h1 : (m - 1) * a < m * a := by omega
    rw [ha_eq, Nat.mul_comm a m]
    exact h1
  exact Nat.div_eq_of_lt_le hle hlt

/-- Every entry `>= 1` bounds the length by the sum. -/
theorem length_le_sum (l : List Nat) (h : ∀ x ∈ l, 1 ≤ x) : l.length ≤ l.sum := by
  induction l with
  | nil => simp
  | cons y ys ih =>
    have hy : 1 ≤ y := h y (by simp)
    have hys : ∀ x ∈ ys, 1 ≤ x := fun x hx => h x (by simp [hx])
    have := ih hys
    simp only [List.length_cons, List.sum_cons]
    omega

/-- Additive form of the collapsed sum (no truncated subtraction). -/
theorem sum_floor_add (m : Nat) (l : List Nat)
    (h1 : ∀ x ∈ l, 1 ≤ x) (h2 : ∀ x ∈ l, x ≤ m) :
    (l.map (fun x => ((m - 1) * x) / m)).sum + l.length = l.sum := by
  induction l with
  | nil => simp
  | cons y ys ih =>
    have hy1 : 1 ≤ y := h1 y (by simp)
    have hy2 : y ≤ m := h2 y (by simp)
    have hys1 : ∀ x ∈ ys, 1 ≤ x := fun x hx => h1 x (by simp [hx])
    have hys2 : ∀ x ∈ ys, x ≤ m := fun x hx => h2 x (by simp [hx])
    have ih' := ih hys1 hys2
    have hfy : ((m - 1) * y) / m = y - 1 := floor_last_unit m y hy1 hy2
    simp only [List.map_cons, List.sum_cons, List.length_cons, hfy]
    omega

/-- Subtraction form: the test value at `u = m - 1` is `sum a - N`. -/
theorem sum_floor_sub (m : Nat) (l : List Nat)
    (h1 : ∀ x ∈ l, 1 ≤ x) (h2 : ∀ x ∈ l, x ≤ m) :
    (l.map (fun x => ((m - 1) * x) / m)).sum = l.sum - l.length := by
  have h := sum_floor_add m l h1 h2
  omega

/-- **Arithmetic core.**  With `N ≤ k * m` (true for tuples: `sum a ≥ N`),
the test at `u = m - 1` holds iff `2k = N`. -/
theorem sheet_iff (m N k : Nat) (hm : 2 ≤ m) (hN : N ≤ k * m) :
    k * m - N = k * (m - 2) ↔ 2 * k = N := by
  have hm2 : m - 2 + 2 = m := Nat.sub_add_cancel hm
  have hkm : k * (m - 2) + 2 * k = k * m := by
    rw [Nat.mul_comm 2 k, ← Nat.mul_add, hm2]
  have hA : k * (m - 2) = k * m - 2 * k := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_comm k 2]
  have h2k : 2 * k ≤ k * m := by
    rw [Nat.mul_comm 2 k]
    exact Nat.mul_le_mul_left k hm
  constructor
  · intro h
    have hN2 : N ≤ k * (m - 2) + 2 * k := by omega
    have h1 : k * (m - 2) + 2 * k - N = k * (m - 2) := by
      rw [hkm]
      exact h
    have h2 : k * (m - 2) + 2 * k = k * (m - 2) + N :=
      (Nat.sub_eq_iff_eq_add hN2).mp h1
    exact Nat.add_left_cancel h2
  · intro h
    rw [hA]
    omega

/-- Geometric form: for `X_m^n` (with `N = n + 2 ≤ k * m`) the test at
`u = m - 1` holds iff `2k = n + 2`, i.e. `k = n/2 + 1`. -/
theorem only_middle_sheet (m n k : Nat) (hm : 2 ≤ m) (hN : n + 2 ≤ k * m) :
    k * m - (n + 2) = k * (m - 2) ↔ 2 * k = n + 2 :=
  sheet_iff m (n + 2) k hm hN

/-- **Tuple form.**  If a tuple `a` with `1 ≤ a_i ≤ m` and `sum a = k * m`
passes the test at `u = m - 1`, then `2k = N`: it lies on the middle sheet. -/
theorem tuple_forced_middle (m k : Nat) (hm : 2 ≤ m) (l : List Nat)
    (h1 : ∀ x ∈ l, 1 ≤ x) (h2 : ∀ x ∈ l, x ≤ m) (hsum : l.sum = k * m) :
    (l.map (fun x => ((m - 1) * x) / m)).sum = k * (m - 2) → 2 * k = l.length := by
  intro htest
  have hval := sum_floor_sub m l h1 h2
  rw [hval, hsum] at htest
  have hN : l.length ≤ k * m := by
    have := length_le_sum l h1
    omega
  exact (sheet_iff m l.length k hm hN).mp htest

#print axioms floor_last_unit
#print axioms sum_floor_add
#print axioms sum_floor_sub
#print axioms sheet_iff
#print axioms only_middle_sheet
#print axioms tuple_forced_middle