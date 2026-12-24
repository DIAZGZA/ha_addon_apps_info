ARG BUILD_FROM
FROM ${BUILD_FROM}

ENV LANG=C.UTF-8

RUN apk add --no-cache python3

COPY app.py run.sh /
RUN chmod a+x /run.sh

LABEL \
  io.hass.name="Inventario de Apps" \
  io.hass.description="Panel de add-ons instalados: versión, última actualización y si hay nueva versión" \
  io.hass.type="addon" \
  maintainer="DIAZGZA"

CMD [ "/run.sh" ]
