# Local preview server: Apache, so .htaccess behaves like it does on SiteGround.
FROM httpd:2.4-alpine

# Enable mod_rewrite, mod_headers, mod_expires and honor .htaccess files.
RUN sed -i \
      -e 's/^#\(LoadModule rewrite_module\)/\1/' \
      -e 's/^#\(LoadModule headers_module\)/\1/' \
      -e 's/^#\(LoadModule expires_module\)/\1/' \
      /usr/local/apache2/conf/httpd.conf \
 && sed -i '/<Directory "\/usr\/local\/apache2\/htdocs">/,/<\/Directory>/ s/AllowOverride None/AllowOverride All/' \
      /usr/local/apache2/conf/httpd.conf \
 && echo 'ServerName localhost' >> /usr/local/apache2/conf/httpd.conf \
 && rm -rf /usr/local/apache2/htdocs/*

COPY . /usr/local/apache2/htdocs/

EXPOSE 80
