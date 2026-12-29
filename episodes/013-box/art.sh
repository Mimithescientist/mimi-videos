#!/bin/bash
# renders every still for this video into art/ (about 20 minutes)
cd "$(dirname "$0")"; R(){ python3 build3d.py "$1" "art/$2" $3 $4 $5 $6 $7 $8 2>&1 | grep -E "DONE|rror:"; }
for m in idle lantern reach nose shield; do R man:$m m_$m.png 275 850 495 1215 3.4 32; done
R tank tank.png 900 640 1180 830 5 32; R fl fl.png 940 760 1080 1120 3 32; R box box.png 800 1050 1010 1210 4.5 32
R p0 p0.png 850 1160 960 1440 3 32; R p1 p1.png 850 1160 1110 1440 4 32; R rv rv.png 40 1420 900 1500 2 24; R vpipe vpipe.png 1010 1360 1100 1880 2 24
R new new.jpg 580 400 1230 1560 3 28; R old oldA.jpg 560 400 1240 1700 2.4 28; R pit pit.jpg 800 1360 1200 1700 2.6 24
R old oldB.jpg 60 700 700 1500 1.8 24; R old oldC.jpg -750 430 -60 1560 1.7 24; R sewer sewer.jpg -750 1770 1500 2260 1.2 24; R old old.jpg -750 250 1500 2700 1 24
echo ALL
