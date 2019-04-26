## Freedom of metaprogramming in homoiconic language

I tried to learn and grok Lisp/Scheme many many times without any progress, in the result, I go my own way:

* I took [[Python]] with all its community support and a huge amount of libraries, and use it as an implementation core (see next)
* Implement homoiconic type system, represents any executable code (*it can be **non-sequential** in principle*: FSM and DataFlow definitions for example)
* Use [[FORTH]] stack/vocabulary model, command line interface and programming style, not for programming, but to define executable structure constructions from the command line.

In result, I’m not limited by traditional Forth/Lisp implementation barriers and can use any mainstream language (C++ will need some homebrew GC). By the other side, I have fully controllable and very compact homoiconic language runtime, which I can tune for any problem I'm faced with.

Yes, you can think that this programming engine too slow, but in case I someday will face with huge data crunching, I can take [[LLVM]] and embed bare metal optimizing compiler right inside of my metaprogramming language implementation. Or I'll generate C or assembly source code, these both ways using functional and logic languages features (it's my preferred research area to write embedded software for very small microcontrollers).