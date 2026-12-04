#!/bin/bash
# Ölü defin #1: yürüme döngülü yeni sürümü havuzdaki eski sürümün yerine koyar (eski .eski olarak saklanır).
export YENILE_KODLAR="${YENILE_KODLAR:-AS_OLUM_01_ISLAM AS_OLUM_01_ISLAM_EN}"
export YENILE_NOT="karakterlere adımlı yürüme eklendi (Ömer 04.12)"
bash sunucu/islem_video_yenile.sh
