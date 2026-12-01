# ZAP Scanning Report

ZAP by [Checkmarx](https://checkmarx.com/).


## Summary of Alerts

| Risk Level | Number of Alerts |
| --- | --- |
| High | 0 |
| Medium | 0 |
| Low | 0 |
| Informational | 3 |




## Insights

| Level | Reason | Site | Description | Statistic |
| --- | --- | --- | --- | --- |
| Medium | Exceeded High | http://host.docker.internal:8001 | Percentage of responses with status code 4xx | 99 % |
| Low | Warning |  | ZAP warnings logged - see the zap.log file for details | 30    |
| Info | Informational | http://host.docker.internal:8001 | Percentage of responses with status code 2xx | 1 % |
| Info | Informational | http://host.docker.internal:8001 | Percentage of endpoints with content type application/json | 100 % |
| Info | Informational | http://host.docker.internal:8001 | Percentage of endpoints with method DELETE | 4 % |
| Info | Informational | http://host.docker.internal:8001 | Percentage of endpoints with method GET | 60 % |
| Info | Informational | http://host.docker.internal:8001 | Percentage of endpoints with method PATCH | 4 % |
| Info | Informational | http://host.docker.internal:8001 | Percentage of endpoints with method POST | 16 % |
| Info | Informational | http://host.docker.internal:8001 | Percentage of endpoints with method PUT | 13 % |
| Info | Informational | http://host.docker.internal:8001 | Count of total endpoints | 84    |







## Alerts

| Name | Risk Level | Number of Instances |
| --- | --- | --- |
| A Client Error response code was returned by the server | Informational | 75 |
| Non-Storable Content | Informational | Systemic |
| Storable and Cacheable Content | Informational | Systemic |




## Alert Detail



### [ A Client Error response code was returned by the server ](https://www.zaproxy.org/docs/alerts/100000/)



##### Informational (High)

### Description

A response code of 422 was returned by the server.
This may indicate that the application is failing to handle unexpected input correctly.
Raised by the 'Alert on HTTP Response Code Error' script

* URL: http://host.docker.internal:8001/api/manager/products/10
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/10
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001
  * Node Name: `http://host.docker.internal:8001`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/
  * Node Name: `http://host.docker.internal:8001/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/4243861514463812259
  * Node Name: `http://host.docker.internal:8001/4243861514463812259`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api
  * Node Name: `http://host.docker.internal:8001/api`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/
  * Node Name: `http://host.docker.internal:8001/api/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/7104251135115824676
  * Node Name: `http://host.docker.internal:8001/api/7104251135115824676`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10
  * Node Name: `http://host.docker.internal:8001/api/fridges/10`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/7703522746028214880
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/7703522746028214880`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/actuator/health
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/actuator/health`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/configuration
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/configuration/
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/1677924226681992539
  * Node Name: `http://host.docker.internal:8001/api/fridges/1677924226681992539`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager
  * Node Name: `http://host.docker.internal:8001/api/manager`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/
  * Node Name: `http://host.docker.internal:8001/api/manager/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/6935960139599407768
  * Node Name: `http://host.docker.internal:8001/api/manager/6935960139599407768`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/alerts/10
  * Node Name: `http://host.docker.internal:8001/api/manager/alerts/10`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/alerts/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/alerts/10/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/alerts/10/12912103392542582
  * Node Name: `http://host.docker.internal:8001/api/manager/alerts/10/12912103392542582`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/alerts/6539683884083394691
  * Node Name: `http://host.docker.internal:8001/api/manager/alerts/6539683884083394691`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges/
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges/4917696344762450912
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges/4917696344762450912`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/history%3Fperiod=week&date=
  * Node Name: `http://host.docker.internal:8001/api/manager/history (date,period)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items
  * Node Name: `http://host.docker.internal:8001/api/manager/items`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/
  * Node Name: `http://host.docker.internal:8001/api/manager/items/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/10
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/10/8581276179634030479
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10/8581276179634030479`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/4295067894463080108
  * Node Name: `http://host.docker.internal:8001/api/manager/items/4295067894463080108`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10/1493364291558862568
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10/1493364291558862568`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/733839342816192987
  * Node Name: `http://host.docker.internal:8001/api/manager/products/733839342816192987`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/2927141440544498649
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/2927141440544498649`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition
  * Node Name: `http://host.docker.internal:8001/api/recognition`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition/
  * Node Name: `http://host.docker.internal:8001/api/recognition/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `405`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition/2057956317271891523
  * Node Name: `http://host.docker.internal:8001/api/recognition/2057956317271891523`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition/samples/4572821872534379848
  * Node Name: `http://host.docker.internal:8001/api/recognition/samples/4572821872534379848`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition/samples/ZAP
  * Node Name: `http://host.docker.internal:8001/api/recognition/samples/ZAP`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition/samples/ZAP/
  * Node Name: `http://host.docker.internal:8001/api/recognition/samples/ZAP/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges/10
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges/10 ()({"name":ZAP,"location":"John Doe","plan_x":10,"plan_y":10,"plan_w":10,"plan_h":10})`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges/10/ ()({"name":ZAP,"location":"John Doe","plan_x":10,"plan_y":10,"plan_w":10,"plan_h":10})`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10 ()({"name":ZAP,"category_id":10,"new_category":"John Doe","unit":"John Doe","unit_weight_g":10,"package_weight_g":10,"shelf_life_days":10,"recognition_label":"John Doe","icon":10})`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10/ ()({"name":ZAP,"category_id":10,"new_category":"John Doe","unit":"John Doe","unit_weight_g":10,"package_weight_g":10,"shelf_life_days":10,"recognition_label":"John Doe","icon":10})`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/readings
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/readings ()(multipart:reading)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/readings/
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/readings/ ()(multipart:reading)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges ()({name,location,plan_x,plan_y,plan_w,plan_h,shelves,rows_per_shelf})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges/
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges/ ()({name,location,plan_x,plan_y,plan_w,plan_h,shelves,rows_per_shelf})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/10/throw-out
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10/throw-out ()({reason})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `409`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/10/throw-out
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10/throw-out ()({reason})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/items/10/throw-out/
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10/throw-out/ ()({reason})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `409`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products
  * Node Name: `http://host.docker.internal:8001/api/manager/products ()({name,category_id,new_category,unit,unit_weight_g,package_weight_g,shelf_life_days,recognition_label,icon,low_stock_threshold,expiry_warning_days})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/
  * Node Name: `http://host.docker.internal:8001/api/manager/products/ ()({name,category_id,new_category,unit,unit_weight_g,package_weight_g,shelf_life_days,recognition_label,icon,low_stock_threshold,expiry_warning_days})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10/restore
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10/restore`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/products/10/restore/
  * Node Name: `http://host.docker.internal:8001/api/manager/products/10/restore/`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition
  * Node Name: `http://host.docker.internal:8001/api/recognition ()(multipart:image)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/recognition/
  * Node Name: `http://host.docker.internal:8001/api/recognition/ ()(multipart:image)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/configuration
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/configuration
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/configuration/
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration/ ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/10
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10 ()({low_stock_threshold,expiry_warning_days})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/10
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10 ()({low_stock_threshold,expiry_warning_days})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/10/
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10/ ()({low_stock_threshold,expiry_warning_days})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/computeMetadata/v1/
  * Node Name: `http://host.docker.internal:8001/computeMetadata/v1/ ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/latest/meta-data/
  * Node Name: `http://host.docker.internal:8001/latest/meta-data/ ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/metadata/instance
  * Node Name: `http://host.docker.internal:8001/metadata/instance ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/metadata/v1
  * Node Name: `http://host.docker.internal:8001/metadata/v1 ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/opc/v1/instance/
  * Node Name: `http://host.docker.internal:8001/opc/v1/instance/ ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/opc/v2/instance/
  * Node Name: `http://host.docker.internal:8001/opc/v2/instance/ ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://host.docker.internal:8001/openstack/latest/meta_data.json
  * Node Name: `http://host.docker.internal:8001/openstack/latest/meta_data.json ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``


Instances: 75

### Solution



### Reference



#### CWE Id: [ 388 ](https://cwe.mitre.org/data/definitions/388.html)


#### WASC Id: 20

#### Source ID: 4

### [ Non-Storable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are not storable by caching components such as proxy servers. If the response does not contain sensitive, personal or user-specific information, it may benefit from being stored and cached, to improve performance.

* URL: http://host.docker.internal:8001/api/manager/rules/10
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `DELETE `
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/history%3Fperiod=week&date=
  * Node Name: `http://host.docker.internal:8001/api/manager/history (date,period)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/fridges/10
  * Node Name: `http://host.docker.internal:8001/api/manager/fridges/10 ()({"name":ZAP,"location":"John Doe","plan_x":10,"plan_y":10,"plan_w":10,"plan_h":10})`
  * Method: `PATCH`
  * Parameter: ``
  * Attack: ``
  * Evidence: `PATCH `
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/fridges/10/configuration
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration ()({rows:[{row_id,product_id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `PUT `
  * Other Info: ``
* URL: http://host.docker.internal:8001/api/manager/rules/10
  * Node Name: `http://host.docker.internal:8001/api/manager/rules/10 ()({low_stock_threshold,expiry_warning_days})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `PUT `
  * Other Info: ``

Instances: Systemic


### Solution

The content may be marked as storable by ensuring that the following conditions are satisfied:
The request method must be understood by the cache and defined as being cacheable ("GET", "HEAD", and "POST" are currently defined as cacheable)
The response status code must be understood by the cache (one of the 1XX, 2XX, 3XX, 4XX, or 5XX response classes are generally understood)
The "no-store" cache directive must not appear in the request or response header fields
For caching by "shared" caches such as "proxy" caches, the "private" response directive must not appear in the response
For caching by "shared" caches such as "proxy" caches, the "Authorization" header field must not appear in the request, unless the response explicitly allows it (using one of the "must-revalidate", "public", or "s-maxage" Cache-Control response directives)
In addition to the conditions above, at least one of the following conditions must also be satisfied by the response:
It must contain an "Expires" header field
It must contain a "max-age" response directive
For "shared" caches such as "proxy" caches, it must contain a "s-maxage" response directive
It must contain a "Cache Control Extension" that allows it to be cached
It must have a status code that is defined as cacheable by default (200, 203, 204, 206, 300, 301, 404, 405, 410, 414, 501).

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3

### [ Storable and Cacheable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are storable by caching components such as proxy servers, and may be retrieved directly from the cache, rather than from the origin server by the caching servers, in response to similar requests from other users. If the response data is sensitive, personal or user-specific, this may result in sensitive information being leaked. In some cases, this may even result in a user gaining complete control of the session of another user, depending on the configuration of the caching components in use in their environment. This is primarily an issue where "shared" caching servers such as "proxy" caches are configured on the local network. This configuration is typically found in corporate or educational environments, for instance.

* URL: http://host.docker.internal:8001/api/fridges
  * Node Name: `http://host.docker.internal:8001/api/fridges`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8001/api/fridges/10/configuration
  * Node Name: `http://host.docker.internal:8001/api/fridges/10/configuration`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8001/api/manager/alerts/10/clear
  * Node Name: `http://host.docker.internal:8001/api/manager/alerts/10/clear`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8001/api/manager/alerts/check
  * Node Name: `http://host.docker.internal:8001/api/manager/alerts/check`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://host.docker.internal:8001/api/manager/items/10/throw-out
  * Node Name: `http://host.docker.internal:8001/api/manager/items/10/throw-out ()({reason})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`

Instances: Systemic


### Solution

Validate that the response does not contain sensitive, personal or user-specific information. If it does, consider the use of the following HTTP response headers, to limit, or prevent the content being stored and retrieved from the cache by another user:
Cache-Control: no-cache, no-store, must-revalidate, private
Pragma: no-cache
Expires: 0
This configuration directs both HTTP 1.0 and HTTP 1.1 compliant caching servers to not store the response, and to not retrieve the response (without validation) from the cache, in response to a similar request.

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3


