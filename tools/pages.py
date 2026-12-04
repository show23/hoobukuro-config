# プライバシーポリシーとサポートのページを4言語で作る: python3 tools/pages.py
import html, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = 'hoobukuro.support@gmail.com'
M = f'<a href="mailto:{MAIL}">{MAIL}</a>'
NAV = '<nav><a href="#ja">日本語</a><a href="#en">English</a><a href="#zhs">简体中文</a><a href="#zht">繁體中文</a></nav>'
def page(title, secs, foot=''):
    out = [f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="style.css"></head><body>', NAV]
    for sid, h1, upd, items in secs:
        out.append(f'<section id="{sid}"><h1>{h1}</h1><p>{upd}</p>')
        for h, body in items: out.append(f'<h2>{h}</h2>' + ''.join(f'<p>{p}</p>' for p in body.split('\n')))
        out.append('</section>')
    out.append(foot + '</body></html>\n'); return '\n'.join(out)

PRIV = [
('ja', 'プライバシーポリシー(ほおぶくろ隊)', '最終更新日: 2026年12月4日', [
 ('1. 集める情報', '氏名・住所・電話番号・位置情報は集めません。ゲームを遊ぶために、次の情報を扱います。\n・アプリが自動で作るユーザーIDと、ゲーム内の内部ID\n・あなたが付けたプレイヤー名\n・ゲームの進み具合(セーブデータ)\n・引き継ぎを設定した場合のパスワード(暗号化して保管され、私たちが読むことはできません)\n・「Appleでサインイン」を使った場合に Apple から受け取る識別子(メールアドレスと氏名は受け取りません)\n・アプリ内で購入したときの取引番号'),
 ('2. 使う目的', '・機種変更やアプリの入れ直しのときに、続きから遊べるようにするため(引き継ぎ・バックアップ)\n・購入が本物かを Apple に確かめ、不正な購入を防ぐため\n・お問い合わせに対応するため'),
 ('3. 保存先と、使っているサービス', '・Unity Gaming Services(Unity Technologies): ログイン、セーブデータの保存、購入の確認に使います。データは Unity のサーバーに保存されます。\n・GitHub Pages(GitHub, Inc.): イベント情報などの設定ファイルを読み込みます。通信の仕組み上、IPアドレスなどが記録される場合があります。\n・Apple: アプリ内課金の支払いと、「Appleでサインイン」を処理します。私たちがカード情報を受け取ることはありません。\n・Google AdMob(Google LLC): 広告を表示します。広告の配信と効果測定のために、広告IDやIPアドレスなどの端末情報が使われることがあります。iPhoneの「Appにトラッキングしないように要求」を選ぶと、あなたに合わせた広告は表示されません。詳しくは <a href="https://policies.google.com/privacy">Google のプライバシーポリシー</a> をご覧ください。'),
 ('4. 第三者への提供', '法令にもとづく場合を除き、上記のサービス以外に、あなたの情報を渡したり売ったりすることはありません。'),
 ('5. 子どもの利用', '13歳未満の方の個人情報を意図して集めることはありません。'),
 ('6. データの削除', 'アプリの「せってい → データを消す」で、端末内のデータと、サーバーに保存されたアカウント・セーブデータをすべて削除できます。アプリを開けない場合は、ユーザーIDを書いて下のアドレスにご連絡ください。'),
 ('7. 変更・お問い合わせ', f'このポリシーを変える場合は、このページでお知らせします。\nお問い合わせ: {M}'),
]),
('en', 'Privacy Policy (Cheek Pouch Squad)', 'Last updated: December 4, 2026', [
 ('1. Information we handle', 'We do not collect your name, address, phone number, or location. To run the game, we handle the following:\n- A user ID created automatically by the app, and an internal game ID\n- The player name you choose\n- Your game progress (save data)\n- Your password, if you set up account transfer (stored encrypted; we cannot read it)\n- The identifier provided by Apple if you use Sign in with Apple (we do not receive your email address or name)\n- Transaction IDs of in-app purchases'),
 ('2. How we use it', '- To let you continue playing after changing devices or reinstalling the app (transfer and backup)\n- To verify purchases with Apple and prevent fraudulent purchases\n- To respond to your inquiries'),
 ('3. Where data is stored and services we use', '- Unity Gaming Services (Unity Technologies): sign-in, save data storage, and purchase verification. Data is stored on Unity\'s servers.\n- GitHub Pages (GitHub, Inc.): the app downloads a configuration file for event information. As part of normal network communication, data such as your IP address may be recorded.\n- Apple: processes in-app purchase payments and Sign in with Apple. We never receive your payment details.\n- Google AdMob (Google LLC): shows ads. Device information such as the advertising ID and IP address may be used to deliver and measure ads. If you choose "Ask App Not to Track" on iPhone, personalized ads will not be shown. See <a href="https://policies.google.com/privacy">Google\'s Privacy Policy</a> for details.'),
 ('4. Sharing with third parties', 'Except as required by law, we do not share or sell your information to anyone other than the services above.'),
 ('5. Children', 'We do not knowingly collect personal information from children under 13.'),
 ('6. Deleting your data', f'In the app, "Settings → Delete Data" deletes the data on your device as well as your account and save data stored on the server. If you cannot open the app, please email us with your user ID at the address below.'),
 ('7. Changes and contact', f'Changes to this policy will be posted on this page.\nContact: {M}'),
]),
('zhs', '隐私政策(颊囊小队)', '最后更新：2026年12月4日', [
 ('1. 处理的信息', '我们不收集您的姓名、地址、电话号码或位置。为了运行游戏，我们会处理以下信息：\n・应用自动生成的用户ID与游戏内部ID\n・您设定的玩家名称\n・游戏进度(存档数据)\n・设置数据继承时的密码(加密保存，我们无法读取)\n・使用"通过Apple登录"时由 Apple 提供的标识符(我们不会获取您的电子邮件地址和姓名)\n・应用内购买的交易编号'),
 ('2. 使用目的', '・在更换设备或重新安装应用后，让您继续游戏(数据继承与备份)\n・向 Apple 确认购买的真实性，防止欺诈购买\n・回复您的咨询'),
 ('3. 保存位置与使用的服务', '・Unity Gaming Services(Unity Technologies)：用于登录、保存存档数据与确认购买。数据保存在 Unity 的服务器上。\n・GitHub Pages(GitHub, Inc.)：应用会读取活动信息等配置文件。基于网络通信的机制，可能会记录您的IP地址等信息。\n・Apple：处理应用内购买付款与"通过Apple登录"。我们不会获取您的支付信息。\n・Google AdMob(Google LLC)：用于显示广告。可能会使用广告标识符、IP地址等设备信息来投放和衡量广告。在 iPhone 上选择"要求App不跟踪"后，将不会显示个性化广告。详情请参阅 <a href="https://policies.google.com/privacy">Google 隐私政策</a>。'),
 ('4. 向第三方提供', '除法律要求外，我们不会将您的信息提供或出售给上述服务以外的任何人。'),
 ('5. 儿童', '我们不会有意收集13岁以下儿童的个人信息。'),
 ('6. 删除数据', '在应用的「设置 → 删除数据」中，可以删除设备内的数据，以及保存在服务器上的账号与存档数据。如果无法打开应用，请写明您的用户ID并发送邮件至下方地址。'),
 ('7. 变更与联系', f'本政策如有变更，将在本页公布。\n联系方式：{M}'),
]),
('zht', '隱私權政策(頰囊小隊)', '最後更新：2026年12月4日', [
 ('1. 處理的資訊', '我們不收集您的姓名、地址、電話號碼或位置。為了執行遊戲，我們會處理以下資訊：\n・應用程式自動產生的用戶ID與遊戲內部ID\n・您設定的玩家名稱\n・遊戲進度(存檔資料)\n・設定資料繼承時的密碼(加密保存，我們無法讀取)\n・使用「透過Apple登入」時由 Apple 提供的識別碼(我們不會取得您的電子郵件地址與姓名)\n・應用程式內購買的交易編號'),
 ('2. 使用目的', '・在更換裝置或重新安裝應用程式後，讓您繼續遊戲(資料繼承與備份)\n・向 Apple 確認購買的真實性，防止詐欺購買\n・回覆您的詢問'),
 ('3. 保存位置與使用的服務', '・Unity Gaming Services(Unity Technologies)：用於登入、保存存檔資料與確認購買。資料保存在 Unity 的伺服器上。\n・GitHub Pages(GitHub, Inc.)：應用程式會讀取活動資訊等設定檔。基於網路通訊的機制，可能會記錄您的IP位址等資訊。\n・Apple：處理應用程式內購買付款與「透過Apple登入」。我們不會取得您的付款資訊。\n・Google AdMob(Google LLC)：用於顯示廣告。可能會使用廣告識別碼、IP位址等裝置資訊來投放及衡量廣告。在 iPhone 上選擇「要求App不要追蹤」後，將不會顯示個人化廣告。詳情請參閱 <a href="https://policies.google.com/privacy">Google 隱私權政策</a>。'),
 ('4. 提供給第三方', '除法律要求外，我們不會將您的資訊提供或出售給上述服務以外的任何人。'),
 ('5. 兒童', '我們不會刻意收集未滿13歲兒童的個人資料。'),
 ('6. 刪除資料', '在應用程式的「設定 → 刪除資料」中，可以刪除裝置內的資料，以及保存在伺服器上的帳號與存檔資料。如果無法開啟應用程式，請寫明您的用戶ID並寄信至下方地址。'),
 ('7. 變更與聯絡', f'本政策如有變更，將於本頁公告。\n聯絡方式：{M}'),
]),
]

SUP = [
('ja', 'サポート(ほおぶくろ隊 - つめこみハムスターRPG)', f'お問い合わせ: {M}', [
 ('お問い合わせのしかた', 'アプリの「せってい → お問い合わせ」から送ると、ユーザーIDとバージョンが自動で入ります。上のアドレスに直接送る場合は、ユーザーID(「せってい → アカウント」に表示)を書いてください。'),
 ('機種変更・引き継ぎ', '前の端末の「せってい → アカウント」でパスワードを設定してください。新しい端末では「せってい → アカウント → 別の端末のデータを引き継ぐ」で、ユーザーIDとパスワードを入力します。「Appleでサインイン」をつないでおけば、Apple ID だけで引き継げます。'),
 ('パスワードを忘れた', 'ユーザーIDと、だいたいの進み具合(ステージ・持っているキャラ)、購入したことがあればその日付を書いて、上のアドレスにご連絡ください。確認できたら、データを戻します。'),
 ('購入したものが届かない', 'アプリを開き直すと、途中で止まっていた購入は自動で受け取れます。消えた場合は「せってい → 購入の復元」をお試しください。それでも届かない場合は、App Store の領収書メールを添えてご連絡ください。'),
 ('データの削除', '「せってい → データを消す」で、アカウントとセーブデータをすべて削除できます。元には戻せません。'),
 ('規約・ポリシー', '<a href="privacy.html">プライバシーポリシー</a> ・ <a href="terms.html">利用規約</a>'),
]),
('en', 'Support (Cheek Pouch Squad: Hamster RPG)', f'Contact: {M}', [
 ('How to contact us', 'Sending from "Settings → Contact" in the app automatically includes your user ID and app version. If you email us directly, please include your user ID (shown in "Settings → Account").'),
 ('Changing devices / Transfer', 'On your old device, set a password in "Settings → Account". On the new device, open "Settings → Account → Transfer data from another device" and enter your user ID and password. If you link Sign in with Apple, you can transfer with just your Apple ID.'),
 ('Forgot your password', 'Email us with your user ID, your approximate progress (stage and heroes you own), and the dates of any purchases. Once confirmed, we will restore your data.'),
 ('Purchased items not received', 'Reopening the app automatically delivers any purchase that was interrupted. If an item is missing, try "Settings → Restore Purchases". If it still does not arrive, contact us with your App Store receipt email.'),
 ('Deleting your data', '"Settings → Delete Data" deletes your account and all save data. This cannot be undone.'),
 ('Policies', '<a href="privacy.html">Privacy Policy</a> ・ <a href="terms.html">Terms of Use</a>'),
]),
('zhs', '客服(颊囊小队 - 仓鼠塞塞RPG)', f'联系方式：{M}', [
 ('联系方式', '从应用的「设置 → 联系我们」发送，会自动附上用户ID和版本号。直接发送邮件时，请写明您的用户ID(显示在「设置 → 账号」中)。'),
 ('更换设备・数据继承', '请在旧设备的「设置 → 账号」中设定密码。在新设备上打开「设置 → 账号 → 继承其他设备的数据」，输入用户ID和密码。如已绑定"通过Apple登录"，只需 Apple ID 即可继承。'),
 ('忘记密码', '请写明用户ID、大致的游戏进度(关卡、拥有的角色)以及购买过的日期，发送邮件至上方地址。确认后我们会为您恢复数据。'),
 ('购买的物品未到账', '重新打开应用后，中途中断的购买会自动领取。如物品丢失，请尝试「设置 → 恢复购买」。仍未到账时，请附上 App Store 的收据邮件与我们联系。'),
 ('删除数据', '在「设置 → 删除数据」中可删除账号与全部存档数据。删除后无法恢复。'),
 ('条款与政策', '<a href="privacy.html">隐私政策</a> ・ <a href="terms.html">使用条款</a>'),
]),
('zht', '客服(頰囊小隊 - 倉鼠塞塞RPG)', f'聯絡方式：{M}', [
 ('聯絡方式', '從應用程式的「設定 → 聯絡我們」寄出，會自動附上用戶ID與版本。直接寄信時，請寫明您的用戶ID(顯示在「設定 → 帳號」中)。'),
 ('更換裝置・資料繼承', '請在舊裝置的「設定 → 帳號」中設定密碼。在新裝置開啟「設定 → 帳號 → 繼承其他裝置的資料」，輸入用戶ID與密碼。若已連結「透過Apple登入」，只需 Apple ID 即可繼承。'),
 ('忘記密碼', '請寫明用戶ID、大概的遊戲進度(關卡、擁有的角色)以及購買過的日期，寄信至上方地址。確認後我們會為您恢復資料。'),
 ('購買的物品未到帳', '重新開啟應用程式後，中途中斷的購買會自動領取。若物品遺失，請嘗試「設定 → 恢復購買」。仍未到帳時，請附上 App Store 的收據郵件與我們聯絡。'),
 ('刪除資料', '在「設定 → 刪除資料」中可刪除帳號與全部存檔資料。刪除後無法復原。'),
 ('條款與政策', '<a href="privacy.html">隱私權政策</a> ・ <a href="terms.html">使用條款</a>'),
]),
]
open(os.path.join(D, 'privacy.html'), 'w').write(page('Privacy Policy - ほおぶくろ隊', PRIV))
open(os.path.join(D, 'support.html'), 'w').write(page('Support - ほおぶくろ隊', SUP))
print('ok')
