program queens
  implicit none
  integer, parameter :: size = 8
  integer :: column(size), solutions

  solutions = 0
  call place(1)
  print '(i3, a)', solutions, ' SOLUTIONS'

contains

  recursive subroutine place(row)
    integer, intent(in) :: row
    integer :: c

    if (row > size) then
      if (solutions == 0) print '(8i2)', column
      solutions = solutions + 1
      return
    end if
    do c = 1, size
      if (safe(row, c)) then
        column(row) = c
        call place(row + 1)
      end if
    end do
  end subroutine place

  logical function safe(row, c)
    integer, intent(in) :: row, c
    integer :: r

    safe = .true.
    do r = 1, row - 1
      if (column(r) == c .or. abs(column(r) - c) == row - r) safe = .false.
    end do
  end function safe

end program queens
