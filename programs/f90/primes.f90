program primes
  implicit none
  integer :: n, i
  logical, allocatable :: is_prime(:)

  read *, n
  allocate (is_prime(n))
  is_prime = .true.
  do i = 2, n
    if (is_prime(i)) then
      print '(i6)', i
      is_prime(2*i:n:i) = .false.
    end if
  end do
end program primes
