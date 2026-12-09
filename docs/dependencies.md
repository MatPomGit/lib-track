# Zależności

TrackObservation, TrackState i PointTracker2D korzystają z biblioteki standardowej Python. Manifest pyproject.toml deklaruje brak zależności runtime. Adaptery NumPy/SciPy, OpenCV, ROS2 pozostają poza zakresem.

Narzędzia build w CI: setuptools i wheel przypięte w manifestie PEP 517; frontend build, packaging i pyproject-hooks przypięte w workflow. Python 3.11; pip check kontroluje zależności. To przypięcie wersji, nie kryptograficzny lockfile ani audyt licencyjny. Audyt supply chain pozostaje NOT_RUN.
