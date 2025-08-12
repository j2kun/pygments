// Examples of different MLIR dialects
module {
  // Arithmetic dialect
  func.func @arithmetic_ops(%arg0: f32, %arg1: f32) -> f32 {
    %0 = arith.addf %arg0, %arg1 : f32
    %1 = arith.mulf %0, %arg1 : f32
    %2 = arith.divf %1, %arg0 : f32
    func.return %2 : f32
  }

  // Memory dialect
  func.func @memory_ops() {
    %c1 = arith.constant 1 : index
    %c10 = arith.constant 10 : index
    %alloc = memref.alloc(%c10) : memref<?xf32>
    %val = arith.constant 42.0 : f32
    memref.store %val, %alloc[%c1] : memref<?xf32>
    %loaded = memref.load %alloc[%c1] : memref<?xf32>
    memref.dealloc %alloc : memref<?xf32>
    func.return
  }

  // Control flow dialect
  func.func @control_flow(%arg0: i1) {
    cf.cond_br %arg0, ^bb1, ^bb2
  ^bb1:
    cf.br ^bb3
  ^bb2:
    cf.br ^bb3
  ^bb3:
    func.return
  }

  // String literals and escape sequences
  func.func @string_examples() {
    %str1 = llvm.mlir.constant("Hello World") : !llvm.ptr<i8>
    %str2 = llvm.mlir.constant("Line1\nLine2\tTabbed") : !llvm.ptr<i8>
    %str3 = llvm.mlir.constant("Quote: \"test\"") : !llvm.ptr<i8>
    func.return
  }
}