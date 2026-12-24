module buffer
  implicit none
  integer, parameter :: max_lines = 100, width = 72
  character(len=width), save :: lines(max_lines), previous(max_lines)
  integer, save :: last = 0, previous_last = 0
  logical, save :: can_undo = .false.

contains

  logical function valid(m, n)
    integer, intent(in) :: m, n

    valid = 1 <= m .and. m <= n .and. n <= last
  end function valid

  subroutine change(new_lines)
    character(len=width), intent(in) :: new_lines(:)

    previous = lines
    previous_last = last
    last = size(new_lines)
    lines(1:last) = new_lines
    can_undo = .true.
  end subroutine change

  subroutine append(k, ok)
    integer, intent(in) :: k
    logical, intent(out) :: ok
    character(len=width) :: text(max_lines), line
    integer :: n

    n = 0
    do
      read '(a)', line
      if (line == '.') exit
      n = n + 1
      text(n) = line
    end do
    ok = 0 <= k .and. k <= last
    if (ok) call change((/lines(1:k), text(1:n), lines(k+1:last)/))
  end subroutine append

  subroutine delete(m, n, ok)
    integer, intent(in) :: m, n
    logical, intent(out) :: ok

    ok = valid(m, n)
    if (ok) call change((/lines(1:m-1), lines(n+1:last)/))
  end subroutine delete

  subroutine move(m, n, k, ok)
    integer, intent(in) :: m, n, k
    logical, intent(out) :: ok

    ok = valid(m, n) .and. 0 <= k .and. k <= last .and. (k < m .or. k >= n)
    if (.not. ok) return
    if (k < m) then
      call change((/lines(1:k), lines(m:n), lines(k+1:m-1), lines(n+1:last)/))
    else
      call change((/lines(1:m-1), lines(n+1:k), lines(m:n), lines(k+1:last)/))
    end if
  end subroutine move

  subroutine substitute(n, old, new, ok)
    integer, intent(in) :: n
    character(len=*), intent(in) :: old, new
    logical, intent(out) :: ok
    character(len=width) :: line
    integer :: start

    ok = valid(n, n)
    if (.not. ok) return
    start = index(lines(n), old)
    ok = start > 0
    if (.not. ok) return
    line = lines(n)(:start-1) // new // lines(n)(start+len(old):)
    call change((/lines(1:n-1), line, lines(n+1:last)/))
  end subroutine substitute

  subroutine print_lines(m, n, ok)
    integer, intent(in) :: m, n
    logical, intent(out) :: ok
    integer :: i

    ok = valid(m, n)
    if (ok) print '(i3, 1x, a)', (i, lines(i), i = m, n)
  end subroutine print_lines

  subroutine find(text)
    character(len=*), intent(in) :: text
    integer :: i

    do i = 1, last
      if (index(lines(i), text) > 0) print '(i3, 1x, a)', i, lines(i)
    end do
  end subroutine find

  subroutine undo(ok)
    logical, intent(out) :: ok

    ok = can_undo
    if (ok) call change((/previous(1:previous_last)/))
  end subroutine undo

end module buffer

program editor
  use buffer
  implicit none
  character(len=80) :: command
  integer :: args(3), slash(3), i
  logical :: ok

  do
    read '(a)', command
    command(80:80) = '/'    ! a slash ends the list of numbers
    if (command(1:1) == 'Q') exit
    slash(1) = index(command, '/')
    slash(2) = slash(1) + index(command(slash(1)+1:), '/')
    slash(3) = slash(2) + index(command(slash(2)+1:), '/')
    args = 0
    read (command(2:), *, iostat=i) args
    ok = .true.
    select case (command(1:1))
    case ('A')
      call append(args(1), ok)
    case ('D')
      call delete(args(1), args(2), ok)
    case ('M')
      call move(args(1), args(2), args(3), ok)
    case ('S')
      call substitute(args(1), command(slash(1)+1:slash(2)-1), &
                      command(slash(2)+1:slash(3)-1), ok)
    case ('P')
      call print_lines(args(1), args(2), ok)
    case ('F')
      call find(command(slash(1)+1:slash(2)-1))
    case ('U')
      call undo(ok)
    case default
      ok = .false.
    end select
    if (.not. ok) print '(a)', '?'
  end do
end program editor
