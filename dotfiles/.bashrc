PS1='\[\e[38;2;168;85;247m\][\u@\h \[\e[38;2;192;132;252m\]\W\[\e[38;2;168;85;247m\]]\$ \[\e[0m\]'
alias ls='ls --color=auto'
alias ll='ls -lah --color=auto'
alias grep='grep --color=auto'

command -v fastfetch >/dev/null 2>&1 && fastfetch

# Machine-specific settings intentionally live outside this repo.
[ -f "$HOME/.bashrc.local" ] && . "$HOME/.bashrc.local"
