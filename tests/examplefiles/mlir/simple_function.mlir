// Simple MLIR function example
func.func @add(%arg0: i32, %arg1: i32) -> i32 {
  %result = arith.addi %arg0, %arg1 : i32
  func.return %result : i32
}

// Function with control flow
func.func @conditional(%arg0: i1, %arg1: i32, %arg2: i32) -> i32 {
  cf.cond_br %arg0, ^bb1, ^bb2
^bb1:
  func.return %arg1 : i32
^bb2:
  func.return %arg2 : i32
}