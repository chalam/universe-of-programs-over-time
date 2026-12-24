module parser
  implicit none
  private
  public :: statement

  integer, save :: variables(iachar('A'):iachar('Z')) = 0
  character(len=80), save :: text
  integer, save :: position
  logical, save :: error

contains

  subroutine statement(line)
    character(len=*), intent(in) :: line
    character :: target
    integer :: value

    text = line
    position = 1
    error = .false.
    target = peek()
    position = position + 1
    if (.not. is_letter(target)) then
      target = ' '
    else if (.not. accept('=')) then
      target = ' '
    end if
    if (target == ' ') position = 1
    value = expression()
    if (error .or. peek() /= ' ') then
      print '(a)', 'ERROR'
    else if (target == ' ') then
      print '(i8)', value
    else
      variables(iachar(target)) = value
    end if
  end subroutine statement

  character function peek()
    do while (text(position:position) == ' ' .and. position < len(text))
      position = position + 1
    end do
    peek = text(position:position)
  end function peek

  logical function accept(wanted)
    character, intent(in) :: wanted

    accept = peek() == wanted
    if (accept) position = position + 1
  end function accept

  logical function is_letter(c)
    character, intent(in) :: c

    is_letter = c >= 'A' .and. c <= 'Z'
  end function is_letter

  recursive function expression() result(value)
    integer :: value

    value = term()
    do
      if (accept('+')) then
        value = value + term()
      else if (accept('-')) then
        value = value - term()
      else
        exit
      end if
    end do
  end function expression

  recursive function term() result(value)
    integer :: value, divisor

    value = factor()
    do
      if (accept('*')) then
        value = value * factor()
      else if (accept('/')) then
        divisor = factor()
        if (divisor == 0) then
          error = .true.
          exit
        end if
        value = value / divisor
      else
        exit
      end if
    end do
  end function term

  recursive function factor() result(value)
    integer :: value, length

    value = 0
    if (accept('-')) then
      value = -factor()
    else if (accept('(')) then
      value = expression()
      if (.not. accept(')')) error = .true.
    else if (is_letter(peek())) then
      value = variables(iachar(peek()))
      position = position + 1
    else
      length = verify(text(position:), '0123456789') - 1
      if (length == 0) then
        error = .true.
      else
        read (text(position:position+length-1), *) value
        position = position + length
      end if
    end if
  end function factor

end module parser

program calc
  use parser
  implicit none
  character(len=72) :: line
  integer :: n, i

  read *, n
  do i = 1, n
    read '(a)', line
    call statement(line)
  end do
end program calc
