module Dialogue10 (module Dialogue10, Array, (!), bounds, elems, listArray, Ix(..)) where   -- the Haskell 1.0 stream I/O model (Report v1.0, 1990, section 7), interpreted over Haskell 98 IO
import Prelude hiding (interact)
import Array (Array, (!), bounds, elems, listArray, Ix(..))
import qualified Array as A
infix 1 :=
data Assoc a b = a := b      -- Haskell 1.0 array associations
accumArray :: Ix a => (e -> v -> e) -> e -> (a, a) -> [Assoc a v] -> Array a e
accumArray f z b as = A.accumArray f z b [(i, v) | i := v <- as]
array :: Ix a => (a, a) -> [Assoc a b] -> Array a b
array b as = A.array b [(i, v) | i := v <- as]
assocs :: Ix a => Array a b -> [Assoc a b]
assocs a = [i := v | (i, v) <- A.assocs a]
data Request  = ReadChan String | AppendChan String String
data Response = Success | Str String | Failure IOErr
data IOErr    = OtherError String
type Dialogue = [Response] -> [Request]
type SuccCont = Dialogue
type StrCont  = String -> Dialogue
type FailCont = IOErr -> Dialogue
stdin, stdout :: String
stdin = "stdin" ; stdout = "stdout"
done :: Dialogue
done _ = []
exit, abort :: FailCont
exit _ _ = [] ; abort _ _ = []
readChan :: String -> FailCont -> StrCont -> Dialogue
readChan c _ s rs = ReadChan c : case rs of { Str x : r -> s x r ; _ : _ -> [] ; [] -> [] }
appendChan :: String -> String -> FailCont -> SuccCont -> Dialogue
appendChan c x _ s rs = AppendChan c x : (case rs of (_:r) -> s r)
interact :: (String -> String) -> Dialogue
interact f = readChan stdin exit (\x -> appendChan stdout (f x) exit done)
runDialogue :: Dialogue -> IO ()
runDialogue d = do { inp <- getContents ; let {rs = map resp (d rs) ; resp (ReadChan _) = Str inp ; resp _ = Success} ; mapM_ act (d' inp) }
  where d' inp = let { rq = d rs ; rs = answers inp rq } in rq
        answers inp ~(q:qs) = ans inp q : answers inp qs
        ans inp (ReadChan _) = Str inp
        ans _ _ = Success
        act (AppendChan _ s) = putStr s
        act _ = return ()
