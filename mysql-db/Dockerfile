
FROM mysql:8.0

ENV MYSQL_ROOT_PASSWORD=root123

ENV MYSQL_DATABASE=shopping_db

ENV MYSQL_USER=harshad

ENV MYSQL_PASSWORD=harshad123

COPY init.sql /docker-entrypoint-initdb.d/

EXPOSE 3306
