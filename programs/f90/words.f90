program words
  implicit none
  type entry
    character(len=12) :: word
    integer :: count
  end type entry
  type (entry) :: table(100), keep
  character(len=80) :: line
  integer :: lines, used, i, j, blank

  read *, lines
  used = 0
  do i = 1, lines
    read '(a)', line
    line = adjustl(line)
    do while (line /= ' ')
      blank = index(line, ' ')
      call enter(line(1:blank))
      line = adjustl(line(blank:))
    end do
  end do

  do i = 2, used
    keep = table(i)
    j = i - 1
    do while (j >= 1)
      if (.not. precedes(keep, table(j))) exit
      table(j+1) = table(j)
      j = j - 1
    end do
    table(j+1) = keep
  end do
  do i = 1, used
    print '(a, i6)', table(i)%word, table(i)%count
  end do

contains

  subroutine enter(word)
    character(len=*), intent(in) :: word
    integer :: k

    do k = 1, used
      if (table(k)%word == word) then
        table(k)%count = table(k)%count + 1
        return
      end if
    end do
    used = used + 1
    table(used) = entry(word, 1)
  end subroutine enter

  logical function precedes(a, b)
    type (entry), intent(in) :: a, b

    if (a%count /= b%count) then
      precedes = a%count > b%count
    else
      precedes = a%word < b%word
    end if
  end function precedes

end program words
