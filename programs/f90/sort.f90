program sort
  implicit none
  integer :: n, i, j(1)
  integer, allocatable :: a(:)

  read *, n
  allocate (a(n))
  read *, a
  do i = 1, n - 1
    j = i - 1 + minloc(a(i:n))
    a((/i, j(1)/)) = a((/j(1), i/))
  end do
  print '(i6)', a
end program sort
