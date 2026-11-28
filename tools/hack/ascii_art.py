#!/usr/bin/env python3
"""
ASCII art banners for the hack's .txt documents (hack). Original drawings.

  ascii_art.py            prints them all
Library: banner(name, title, subtitle='') -> the art with a title box beside/below it.
"""

ART = {
    'sylveon': r'''
        /\      .-~~-.      /\
       /  \    (  ()  )    /  \
      / /\ \___ '-..-' ___/ /\ \
      \ \/  /   \    /   \  \/ /
       \   |  .-.\  /.-.  |   /
        |  | (o  )  (  o) |  |       ~~~~o
        |   \ '-'    '-' /   |   ~~~~
         \   \    \/    /   /~~~~
       ~~~\   '-.____.-'   /
     o~~~~ \_______________/
              /  /  \  \
             (__/    \__)
''',
    'eevee': r'''
        /\               /\
       /  \             /  \
      /    \___________/    \
     |   .-'           '-.   |
      \ /   .-.     .-.   \ /
       |   ( o )   ( o )   |
       |    '-'  _  '-'    |
        \       (_)       /
     ~~~~'.     \_/     .'~~~~
    ~~~~~~~'-._______.-'~~~~~~~
          (___/     \___)
''',
    'pokeball': r'''
              _.-"""""""""-._
           .-'               '-.
         .'                     '.
        /                         \
       |                           |
       |___________.---.___________|
       |           ( o )           |
       |           '---'           |
        \                         /
         '.                     .'
           '-.               .-'
              '-..._____...-'
''',
    'moltres': r'''
               __    ___
         .-~~-/  \.-' _ '-.
        (  ___\__/  ( o ) )>
         '-'  \     '-.-'   \
     ~~~~~\____\    /\  ____/~~~~
   ~~~~~~~~~~~~~\  /  \/~~~~~~~~~~~
      ~~~~~~~~~~~\/   /~~~~~~~
            ~~~~~~\  /~~~~
                   \/
''',
    'vulpix': r'''
                 .-.   .-.
                /   \ /   \
               |  .-' '-.  |
                \/  .-.  \/        *  .
                |  (o o)  |     .  *
                 \  \^/  /   * ~~~
          ~~~~~~~ '-._.-' ~~~~~~
       ~~~~ ~~ ~~/       \~~ ~~ ~~~~
         *  ~~  (__/   \__)  ~~  *
''',
}


def banner(name, title, subtitle=''):
    art = ART[name].strip('\n').split('\n')
    width = max(len(l) for l in art)
    lines = [l.rstrip() for l in art]
    rule = '=' * max(len(title), len(subtitle), 40)
    out = lines + ['', title, rule]
    if subtitle:
        out.insert(len(lines) + 2, subtitle)
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    for k in ART:
        print(banner(k, k.upper()))
