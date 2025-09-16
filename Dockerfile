FROM docker.io/jlesage/mkvtoolnix

ENV PIP_BREAK_SYSTEM_PACKAGES=1
RUN apk update && apk add python3 py-pip
RUN pip install srt ass
