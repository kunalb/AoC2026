import Std.Data.HashMap

def test := #["1", "2", "1"]

def countPairs (l : Array String) : Array Nat := 
  let arr := l |> Array.map String.toNat! |> Array.foldl 
                (fun acc x => acc.alter x (fun y => 
                      match y with 
                      | some val => (val + 1 : Nat)
                      | none => (1 : Nat)))
                Std.HashMap.emptyWithCapacity
                |> Std.HashMap.toArray
  (arr.qsort (fun a b => a.2 < b.2)).map (·.1)


def mul (xs : Array Nat) : Nat := xs.foldl Mul.mul 1
 
def main : IO Unit := do
  let input <- IO.getStdin
  let lines <- input.lines
  let pairs := countPairs lines

  IO.println s!"{mul (pairs.reverse.take 3)}"
  IO.println s!"{mul (pairs.take 3)}"
