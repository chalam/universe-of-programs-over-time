program linear
  implicit none
  double precision, allocatable :: a(:,:), x(:)
  integer :: n, i
  logical :: singular

  read *, n
  allocate (a(n,n+1), x(n))
  do i = 1, n
    read *, a(i,:)
  end do
  call solve(a, x, singular)
  if (singular) then
    print '(a)', 'SINGULAR'
  else
    print '(a, i2, a, f9.3)', ('X ', i, ' = ', x(i), i = 1, n)
  end if

contains

  subroutine solve(a, x, singular)
    double precision, intent(inout) :: a(:,:)
    double precision, intent(out) :: x(:)
    logical, intent(out) :: singular
    double precision :: row(size(a, 2))
    integer :: n, k, i, p(1)

    n = size(x)
    singular = .true.
    do k = 1, n
      p = k - 1 + maxloc(abs(a(k:n,k)))
      row = a(p(1),:)
      a(p(1),:) = a(k,:)
      a(k,:) = row
      if (abs(a(k,k)) < 1d-4) return
      do i = k + 1, n
        a(i,k:) = a(i,k:) - a(i,k) / a(k,k) * a(k,k:)
      end do
    end do
    do i = n, 1, -1
      x(i) = (a(i,n+1) - dot_product(a(i,i+1:n), x(i+1:n))) / a(i,i)
    end do
    singular = .false.
  end subroutine solve

end program linear
