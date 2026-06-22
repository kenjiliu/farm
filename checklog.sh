#!/bin/sh
#
. $HOME/.cron_env
. $HOME/farm/venv/bin/activate
export PYTHONIOENCODING=utf-8

TODAY=$(date +"%Y-%m-%d")
#TODAY="2020-07-25"
now_time=$(date +"%H:%M:%S")
 
FIND=`grep $TODAY /tmp/kenji_crontab.log`
#echo $TODAY
if [ -z "$FIND" ]
then
	#python3 /home/kenji/farm/ifttt_ftd_to_line.py
	python3 $HOME/farm/apt_line_notify.py
else
	echo "今日已經傳送！ #$now_time"
fi
