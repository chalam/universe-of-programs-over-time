module lisp_system
  implicit none
  private
  public :: init, read_line, read_expression, evaluate, write_expression, nil

  integer, parameter :: symbol = 1, number = 2, pair = 3, max_cells = 20000

  type cell
    integer :: kind
    integer :: car              ! symbol: global value, number: its value
    integer :: cdr
    character(len=10) :: name
  end type cell

  type (cell), save :: cells(max_cells)
  integer, save :: used = 0
  integer, save :: nil, t
  character(len=80), save :: text
  integer, save :: position

contains

  subroutine init
    nil = intern('NIL')
    t = intern('T')
  end subroutine init

  integer function new_cell(kind, car, cdr)
    integer, intent(in) :: kind, car, cdr

    if (used == max_cells) stop 'OUT OF CELLS'
    used = used + 1
    cells(used) = cell(kind, car, cdr, ' ')
    new_cell = used
  end function new_cell

  integer function cons(a, d)
    integer, intent(in) :: a, d

    cons = new_cell(pair, a, d)
  end function cons

  integer function intern(name)
    character(len=*), intent(in) :: name

    do intern = 1, used
      if (cells(intern)%kind == symbol .and. cells(intern)%name == name) return
    end do
    intern = new_cell(symbol, 0, 0)
    cells(intern)%car = intern    ! evaluates to itself
    cells(intern)%name = name
  end function intern

  integer function car(x)
    integer, intent(in) :: x

    car = cells(x)%car
  end function car

  integer function cdr(x)
    integer, intent(in) :: x

    cdr = cells(x)%cdr
  end function cdr

  integer function second(x)
    integer, intent(in) :: x

    second = car(cdr(x))
  end function second

  integer function truth(condition)
    logical, intent(in) :: condition

    truth = merge(t, nil, condition)
  end function truth

  subroutine read_line
    read '(a)', text
    position = 1
  end subroutine read_line

  character function peek()
    do while (text(position:position) == ' ')
      position = position + 1
    end do
    peek = text(position:position)
  end function peek

  recursive function read_expression() result(x)
    integer :: x, length, value, status
    character(len=80) :: word

    if (peek() == '(') then
      position = position + 1
      x = read_rest()
      return
    end if
    length = scan(text(position:), ' ()') - 1
    word = text(position:position+length-1)
    position = position + length
    if (verify(word(1:length), '-0123456789') == 0) then
      read (word, *) value
      x = new_cell(number, value, 0)
    else
      x = intern(word(1:length))
    end if
  end function read_expression

  recursive function read_rest() result(x)
    integer :: x

    select case (peek())
    case (')')
      position = position + 1
      x = nil
    case ('.')
      position = position + 1
      x = read_expression()
      if (peek() == ')') position = position + 1
    case default
      x = read_expression()
      x = cons(x, read_rest())
    end select
  end function read_rest

  recursive subroutine write_expression(x)
    integer, intent(in) :: x
    character(len=12) :: digits
    integer :: rest

    select case (cells(x)%kind)
    case (symbol)
      call put(trim(cells(x)%name))
    case (number)
      write (digits, '(i12)') car(x)
      call put(trim(adjustl(digits)))
    case (pair)
      call put('(')
      call write_expression(car(x))
      rest = cdr(x)
      do while (cells(rest)%kind == pair)
        call put(' ')
        call write_expression(car(rest))
        rest = cdr(rest)
      end do
      if (rest /= nil) then
        call put(' . ')
        call write_expression(rest)
      end if
      call put(')')
    end select
  end subroutine write_expression

  subroutine put(string)
    character(len=*), intent(in) :: string

    write (*, '(a)', advance='no') string
  end subroutine put

  recursive function evaluate(x, env) result(value)
    integer, intent(in) :: x, env
    integer :: value, clause, binding

    value = x
    select case (cells(x)%kind)
    case (symbol)
      binding = env
      do while (binding /= nil)
        if (car(car(binding)) == x) exit
        binding = cdr(binding)
      end do
      if (binding /= nil) then
        value = cdr(car(binding))
      else
        value = car(x)
      end if
    case (pair)
      select case (cells(car(x))%name)
      case ('QUOTE')
        value = second(x)
      case ('LAMBDA')
        value = x
      case ('DEFINE')
        value = second(x)
        cells(value)%car = evaluate(second(cdr(x)), env)
      case ('COND')
        clause = cdr(x)
        do while (clause /= nil)
          if (evaluate(car(car(clause)), env) /= nil) exit
          clause = cdr(clause)
        end do
        value = nil
        if (clause /= nil) value = evaluate(second(car(clause)), env)
      case default
        value = apply(evaluate(car(x), env), evaluate_list(cdr(x), env), env)
      end select
    end select
  end function evaluate

  recursive function evaluate_list(x, env) result(list)
    integer, intent(in) :: x, env
    integer :: list

    list = nil
    if (x == nil) return
    list = evaluate(car(x), env)
    list = cons(list, evaluate_list(cdr(x), env))
  end function evaluate_list

  recursive function apply(f, args, env) result(value)
    integer, intent(in) :: f, args, env
    integer :: value, name, arg, inner

    if (cells(f)%kind == symbol) then
      value = builtin(cells(f)%name, car(args), car(cdr(args)))
      return
    end if
    inner = env
    name = second(f)
    arg = args
    do while (name /= nil)
      inner = cons(cons(car(name), car(arg)), inner)
      name = cdr(name)
      arg = cdr(arg)
    end do
    value = evaluate(second(cdr(f)), inner)
  end function apply

  integer function builtin(name, x, y)
    character(len=*), intent(in) :: name
    integer, intent(in) :: x, y

    select case (name)
    case ('CAR')
      builtin = car(x)
    case ('CDR')
      builtin = cdr(x)
    case ('CONS')
      builtin = cons(x, y)
    case ('ATOM')
      builtin = truth(cells(x)%kind /= pair)
    case ('EQ')
      builtin = truth(x == y .or. (cells(x)%kind == number .and. &
                      cells(y)%kind == number .and. car(x) == car(y)))
    case ('PLUS')
      builtin = new_cell(number, car(x) + car(y), 0)
    case ('DIFFERENCE')
      builtin = new_cell(number, car(x) - car(y), 0)
    case ('TIMES')
      builtin = new_cell(number, car(x) * car(y), 0)
    case ('LESSP')
      builtin = truth(car(x) < car(y))
    end select
  end function builtin

end module lisp_system

program lisp
  use lisp_system
  implicit none
  integer :: n, i

  call init
  read *, n
  do i = 1, n
    call read_line
    call write_expression(evaluate(read_expression(), nil))
    print '()'
  end do
end program lisp
