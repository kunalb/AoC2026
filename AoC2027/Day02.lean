import Std.Data.HashMap

def order := "roygbv"
def lookup := order.toList.zipIdx |> Std.HashMap.ofList
def len := order.length

def dist (a b : Nat) : Nat :=
  if a <= b then len + a - b else a - b

def parse (s : String) : Except String (Array Nat) :=
  s.chars.toArray.mapM fun ch => 
    match lookup[ch]? with
    | some idx => .ok idx
    | none     => .error s!"Unexpected character: '{ch}'"

def part1 (steps : Array Nat) : Nat :=
  steps.foldl
    (fun (pt, d) ch => (ch, d + dist ch pt))
    (0, 0)
    |>.2

def part2 (steps : Array Nat) : Nat :=
  let counts := steps.foldl 
    (fun m ch => m.alter ch (fun x => some (x.getD 0 + 1)))
    (∅ : Std.HashMap Nat Nat)

  (1...len).toList.reverse
    |>.filterMap (fun c => counts[c]?.map (c, ·))
    |>.foldl
      (fun (pt, d) (ct, n) => (ct, d + dist ct pt + len * (n - 1)))
      (0, len * counts.getD 0 0)
    |>.2

def main : IO Unit := do
  let line ← (← IO.getStdin).readToEnd 
  let program := line.trimAscii.toString
  let steps ← IO.ofExcept (parse program)
  IO.println (part1 steps)
  IO.println (part2 steps)



