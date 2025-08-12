// Tensor operation examples with type aliases and attribute aliases
!matrix = tensor<2x3xf32>
!vector = tensor<3xf32>
#map = affine_map<(d0, d1) -> (d0, d1)>
#dense_attr = dense<[[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]> : tensor<2x3xf32>

func.func @matrix_mul(%lhs: !matrix, %rhs: !vector) -> !vector {
  %0 = "tensor.empty"() : () -> !vector
  %1 = linalg.matvec ins(%lhs, %rhs : !matrix, !vector) outs(%0 : !vector) -> !vector
  func.return %1 : !vector
}

func.func @create_constant() -> !matrix {
  %cst = arith.constant #dense_attr : !matrix
  func.return %cst : !matrix
}

// Function with attributes and nested regions
func.func @with_attributes(%arg0: memref<?xf32>) attributes {sym_visibility = "private"} {
  %c0 = arith.constant 0 : index
  %dim = memref.dim %arg0, %c0 : memref<?xf32>
  scf.for %i = %c0 to %dim step %c0 {
    %val = memref.load %arg0[%i] : memref<?xf32>
    %newval = arith.addf %val, %val : f32
    memref.store %newval, %arg0[%i] : memref<?xf32>
  }
  func.return
}