program payroll
  implicit none
  character(len=10) :: name
  integer :: n, i, dept, last_dept, hours, rate
  double precision :: gross, dept_total, grand_total

  read *, n
  last_dept = 0
  dept_total = 0
  grand_total = 0
  do i = 1, n
    read *, dept, name, hours, rate
    if (last_dept /= 0 .and. dept /= last_dept) call finish_dept
    last_dept = dept
    gross = (hours + max(hours - 40, 0) / 2d0) * rate / 100
    dept_total = dept_total + gross
    print '(i3, 1x, a10, i4, f11.2)', dept, name, hours, gross
  end do
  call finish_dept
  print '(a, f11.2)', 'GRAND TOTAL', grand_total

contains

  subroutine finish_dept
    print '(a, i3, a, f11.2)', 'DEPT ', last_dept, ' TOTAL', dept_total
    grand_total = grand_total + dept_total
    dept_total = 0
  end subroutine finish_dept

end program payroll
