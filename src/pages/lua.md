Where to begin
Everything on a CitizenIV server is written in Lua. It is a small language: the basics take an evening, and this section teaches the part you need here.

## Pick your way

| You | Read |
|---|---|
| Have never programmed | [First steps](lua-basics.html), [Choices and loops](lua-logic.html), [Functions and tables](lua-functions.html), then [a game in the chat](lua-practice.html) |
| Know another language | [Lua for programmers](lua-switch.html), then [a game in the chat](lua-practice.html) |
| Know Lua already | [Threads and Wait](threads.html) and [quirks of server Lua](server-lua.html) |

## Where to try the code

The quickest way is the [demo page of Lua](https://www.lua.org/demo.html): paste an example, run it and look at the result. It knows nothing about the game, but it is enough for the first lessons.

Later you will write scripts for your own server. Two things are handy for that:

- a text editor that colours code, for example Notepad++ or Visual Studio Code. Save files in UTF-8;
- [a server on your computer](server-start.html). It is free and works without the internet.

## Where to see the result

| Where the code runs | How to show something |
|---|---|
| Demo page | `print('Hello')` |
| Server script | `print('Hello')`, the text appears in the server window |
| Client script | `Citizen.Trace('Hello\n')`, the text appears in the ++F8++ console |

`\n` at the end starts a new line. `print` adds it by itself, `Citizen.Trace` doesn't.
