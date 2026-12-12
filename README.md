# Где скачать VPN-клиент: реестр источников Nordic VPN

Сверяйте ссылку с сайтом или репозиторием самого издателя. В реестре 8 клиентов, 37 сочетаний платформы и канала и 23 уникальных адреса. Для каждой строки указаны источник издателя, ID приложения или имя репозитория, если они есть, и результат запроса к странице.

[CSV](data/sources.csv) · [JSON](data/sources.json) · [Методика и поля](METHOD.md) · [Как цитировать](CITATION.cff)

## Источники по приложениям

| Приложение | Магазины | Релизы и сайт издателя |
| --- | --- | --- |
| Happ | [iPhone · США](https://apps.apple.com/us/app/happ-proxy-utility/id6504287215), [Apple TV · США](https://apps.apple.com/us/app/happ-proxy-utility-for-tv/id6748297274) | [Android](https://github.com/Happ-proxy/happ-android/releases), [Windows, macOS и Linux](https://github.com/Happ-proxy/happ-desktop/releases), [первичный источник](https://www.happ.su/main) |
| Hiddify | [iPhone · США](https://apps.apple.com/us/app/hiddify-proxy-vpn/id6596777532), [Google Play](https://play.google.com/store/apps/details?id=app.hiddify.com) | [Android, Windows, macOS и Linux](https://github.com/hiddify/hiddify-app/releases), [первичный источник](https://github.com/hiddify/hiddify-app#readme) |
| Karing | [iPhone и Apple TV · США](https://apps.apple.com/us/app/karing/id6472431552) | [Android и Windows](https://github.com/KaringX/karing/releases), [macOS и Linux на сайте издателя](https://karing.app/en/download) |
| OpenVPN Connect | [iPhone · США](https://apps.apple.com/us/app/openvpn-connect/id590379981), [Google Play](https://play.google.com/store/apps/details?id=net.openvpn.openvpn) | [Страница загрузок OpenVPN](https://openvpn.net/client/) |
| Tunnelblick | — | [macOS](https://tunnelblick.net/downloads.html) |
| v2rayN | — | [Windows, macOS и Linux](https://github.com/2dust/v2rayN/releases), [первичный источник](https://github.com/2dust/v2rayN#readme) |
| v2rayNG | — | [Android](https://github.com/2dust/v2rayNG/releases), [первичный источник](https://github.com/2dust/v2rayNG#readme) |
| WireGuard | [iPhone · США](https://apps.apple.com/us/app/wireguard/id1441195209), [Mac · США](https://apps.apple.com/us/app/wireguard/id1451685025), [Google Play](https://play.google.com/store/apps/details?id=com.wireguard.android) | [Инструкции и загрузки WireGuard](https://www.wireguard.com/install/) |

## Что показала сверка 12 декабря 2026 года

У Happ сайт издателя указывал два адреса App Store для России с ID `6799917773` и `6783623643` и Google Play с ID `com.happproxy`. Все три дали HTTP 404 в нашем веб-запросе. Страницы релизов Android и настольной версии ответили HTTP 200. В таблице оставили рабочие веб-адреса, а эти три ответа сохранили в выгрузке. [Страница издателя](https://www.happ.su/main) · [Срез v1.0.0](https://github.com/NordicVPN/vpn-client-sources/tree/v1.0.0)

Для Karing издатель направляет на App Store и GitHub Releases и отдельно пишет об отсутствии приложения в Google Play. Для WireGuard ссылки издателя ведут к разным карточкам для iPhone (`1441195209`) и Mac (`1451685025`). Название приложения в этих случаях менее точно, чем ID карточки. [FAQ Karing](https://karing.app/en/faq) · [Установка WireGuard](https://www.wireguard.com/install/)

Проверка фиксирует ответ веб-адреса в конкретное время. Для доступности на устройстве и установки нужен отдельный прогон. [Набор тестовых сценариев](https://github.com/NordicVPN/vpn-app-testing) · [История наблюдений по витринам App Store](https://github.com/NordicVPN/open-data/tree/main/data/ios-storefronts)

## Сообщить об изменении

[Откройте исправление](https://github.com/NordicVPN/vpn-client-sources/issues/new?template=source-correction.yml) и приложите новую ссылку издателя, платформу и дату наблюдения.

Реестр ведёт [Nordic VPN](https://nordic-devs.com/). Данные и тексты доступны по [CC BY 4.0](LICENSE.md).
