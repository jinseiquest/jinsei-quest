/* じんせいクエスト＿キャラ素材：ファイル名の整理（design/drive-rename-map.md の a 区分）
   使い方：script.google.com で新しいプロジェクトを作り、このコードを貼って renameAll を実行する。
   ・ファイルIDで対象を特定し、今の名前が「旧名」と一致するときだけ「新名」に変える（中身は変えない・削除しない）
   ・同じフォルダに新名のファイルがすでにあれば、上書きせず「重複」として記録する
   ・結果は実行ログ（表示 → ログ）に出る */
const FOLDER_ID='1nFDkFAqX2kxm4s3FtFSc1WnbHKuZAE3V';
const RENAMES=[
  ['11Y2EoXzI-GDxkc3FnGLDUtON18l_7CYp','oomori_worried.png','oomori_middle_worried.png'],
  ['1DMhiaYQcPmVbD0FMlNIwPsPFpwsJLkxg','oomori_excited.png','oomori_middle_excited.png'],
  ['1RPz-zFW76fT894mQ0OlfZ6ydV7CTzZcW','oomori_determined.png','oomori_middle_determined.png'],
  ['1xmgguvNsQ8L581csmMU_vy2de4cw-Xsx','mao_excited.png','mao_adult_excited.png'],
  ['13I6HRAf499efQjxSbWTZI4YU9OdTA7CJ','mao_determined.png','mao_adult_determined.png'],
  ['1U2LvMHRswF64UJNMimCGt7xQIAmdpn1p','yui_worried.png','yui_adult_worried.png'],
  ['1YNk_jwmY-CKoG1dNlva50-GcF-N_pwBo','yui_determined.png','yui_adult_determined.png'],
  ['15HozTrPXbIsP8ybSjCfeo5NrQPmwHQeQ','ayaka_embarrassed.png','ayaka_adult_embarrassed.png'],
  ['10zXsUSyoyi0YfafHoMzGQyjiA1FVh9ji','misaki_worried.png','misaki_adult_worried.png'],
  ['1gxW0iYpZupe1XAC0RkPMiPauJ_FXlJIY','chihiro_adult_default.png','chihiro_adult_normal.png'],
  ['1v9yFnVYx8B5P1XyOiNdWWzxAsxjmlL7l','kiryu_veteran_worried.png','kiryu_middle_worried.png'],
  ['11JbVfuM1b84tCJEVTxqDLV-ZOuaQGtwl','kiryu_veteran_embarrassed.png','kiryu_middle_embarrassed.png'],
  ['19YgQ9mGR2RynnQc1QiuPC4-aYYMz53YO','kiryu_veteran_surprised.png','kiryu_middle_surprised.png'],
  ['1z8NS4tIvSZNMhBtxA4RxDoERHsCIrohl','kiryu_veteran_angry.png','kiryu_middle_angry.png'],
  ['17MUMP9wpQuj3G303XyBei4R4nmvhT3Si','kiryu_veteran_sad.png','kiryu_middle_sad.png'],
  ['1kpzaatNWiu3SOd2sFyKfo6ACXTrf-T9-','kiryu_veteran_happy.png','kiryu_middle_happy.png'],
  ['1ijcV5HzteYWbFqd7k0XoQVaUrON3GJLd','kiryu_veteran_normal.png','kiryu_middle_normal.png'],
  ['1Aq0ELterBryOd2DQuwiTKBYXst4y2UFD','chihiro_student_excited.png','chihiro_teen_excited.png'],
  ['1LYtBukQN5MqU3kWW5hUA5YmIPQNrEj-c','chihiro_student_determined.png','chihiro_teen_determined.png'],
  ['1HlJu0UTwljjR2zN88X3eDUTpyNLYsa8b','chihiro_student_relieved.png','chihiro_teen_relieved.png'],
  ['1b5bDEbsE674FgpmtI9eBKRE5rGY-I7I5','chihiro_student_worried.png','chihiro_teen_worried.png'],
  ['1bsD6cbjt45ipjpN5LwRRlR19MFjmnYlR','chihiro_student_embarrassed.png','chihiro_teen_embarrassed.png'],
  ['14gLtNbU1FOV-ZvQaOiWIlj40-AMnKyl1','chihiro_student_surprised.png','chihiro_teen_surprised.png'],
  ['13DOsgVhDTpMJncIrNuETdpxdGKdsbPa3','chihiro_student_angry.png','chihiro_teen_angry.png'],
  ['19hFYuJ_7OQwTGtgNeDpa_iY5mmjGdJN5','chihiro_student_sad.png','chihiro_teen_sad.png'],
  ['1SXcEjk868qIFEf08nVOcON_8y8gojwVu','chihiro_student_happy.png','chihiro_teen_happy.png'],
  ['1xBuUYkRMuaZ3e7t8KVfKUPJR3pnuR428','chihiro_student_default.png','chihiro_teen_normal.png'],
  ['1nJIlv6f12L33n9h_f5XSaxXjBl-nOePD','mao_default.png','mao_adult_normal.png'],
  ['1B7TIceTuKg66F_JuJP_IAIq5J0Z9yx2r','ayaka_default.png','ayaka_adult_normal.png'],
  ['1RKnTLJM0jAMmlvjOHnsXa-G__kFG-K1R','yui_default.png','yui_adult_normal.png'],
  ['1doc15KPgskasKNqLbQ_kAiU7A9qYH8eC','misaki_default.png','misaki_adult_normal.png'],
  ['1uri5XwSvwYpFHds35ziOkNG8HQ4qe4tB','misaki_relieved.png','misaki_adult_relieved.png'],
  ['1fJckU-VUhsuhtSTFXbQ_wSU50gb6stsf','misaki_embarrassed.png','misaki_adult_embarrassed.png'],
  ['1SUord5YK4jpGxnvPjaJEhemc6tU0sO9g','misaki_excited.png','misaki_adult_excited.png'],
  ['1w3zEehoWMp50rNK2IZLD8szBVphGu64r','yui_embarrassed.png','yui_adult_embarrassed.png'],
  ['1DlEAvN08jhtV_XJEYXXJMZbN5vumu1h_','misaki_determined.png','misaki_adult_determined.png'],
  ['1qte1qRlIR90PgxQQ_N1fBRmkA6jUjigP','mao_embarrassed.png','mao_adult_embarrassed.png'],
  ['19coWx6P82d_c3ls-DCzOQz_osAEbUjVV','yui_excited.png','yui_adult_excited.png'],
  ['11aipzmUYR2-qcJoEm3UwsHvIweAOBapT','yui_relieved.png','yui_adult_relieved.png'],
  ['1mkSZdghnFNrjU6ENYS3wurKfN9AyCr8o','ayaka_relieved.png','ayaka_adult_relieved.png'],
  ['1f7Og9M2n7f1oYLVFEbrXVqry8hho82pP','ayaka_excited.png','ayaka_adult_excited.png'],
  ['1gn-I1II3GuboANp5ZXxetd26zaOr5kPq','ayaka_determined.png','ayaka_adult_determined.png'],
  ['1mkJutEZb3kCXCKykBXShp9az3HtuwGPp','ayaka_worried.png','ayaka_adult_worried.png'],
  ['1gU9VRlt9IMq4Lsu9A0Ch9JC5_qURUsjK','mao_worried.png','mao_adult_worried.png'],
  ['1pr_f_Dg9_ekgO2z8FAg6xawhcP8ELpe9','mao_relieved.png','mao_adult_relieved.png']
];
// 任意：全身画像の年代修正と、番号ファイルの名前変更（使う場合は renameAll の対象に OPTIONAL を足す）
const OPTIONAL=[
  ['1yKV9xPWPTXbxCZHwnI8CESlr0FNkRKRl','kiryu_veteran_full.png','kiryu_middle_full.png'],
  ['1y_u5zOB0ddEFzdI2c0y3bU-6ATxDtMen','16.png','ref_me_sheet_16.png'],
  ['1uidKVr0suUrmAze2rGhm0DbJMQpKWOTB','15.png','ref_me_sheet_15.png'],
  ['1ITFlCn7qnUjoqO_uiKrOJRc3U74G-Uj4','14.png','ref_me_sheet_14.png'],
  ['1NlILRVCMqD8yAtDpDko5pFf64GJyv6ZJ','13.png','ref_me_sheet_13.png'],
  ['12AfuM-7D6vk6SgdZbBUfZva4G0PE7v5S','12.png','ref_me_sheet_12.png'],
  ['1cFOBrsC_08Q2mIlZH-zChVysWyHqd3U5','11.png','ref_me_sheet_11.png'],
  ['1aX7HezQeh80A4KejL-OfiHdCf_BUmkSO','10.png','ref_me_full_10.png'],
  ['1S0PreJh0f5UsEKMz9UZrts7VB533NXxA','9.png','ref_me_full_09.png'],
  ['1rF1PoffDZNa9Xk3Y8uccyKFbBIX4SNp2','8.png','ref_me_full_08.png'],
  ['1IUKGgQMds5E6yIFh88ddmZFjRHmYZP57','7.png','ref_me_full_07.png'],
  ['1dJinc2u-YRlHIywU1YpVJS3fJeRktrJt','6.png','ref_me_full_06.png'],
  ['1G9q1cknYOmrAHCmkFG0tCUIh2Dn5kG9Y','5.png','ref_me_full_05.png'],
  ['19TakRZ5ozrK_6O8siSzau1aHIYbFK4rH','4.png','ref_me_full_04.png'],
  ['1-r1_-HZTXorF8-1VKCEekhptiGGU-xYZ','3.png','ref_me_full_03.png'],
  ['1z3nO4tpYiXHZJbgcrNjoDtIlYTDhfTKT','2.png','ref_me_full_02.png'],
  ['1WdKqEMV96va4XiyRDoyfHhDVNZBpUJ4G','1.png','ref_me_full_01.png']
];
function renameAll(){run_(RENAMES)}
function renameOptional(){run_(OPTIONAL)}
function run_(list){
  const folder=DriveApp.getFolderById(FOLDER_ID),names=new Set();
  const it=folder.getFiles();while(it.hasNext())names.add(it.next().getName());
  const res={done:[],skipped:[],dup:[]};
  for(const [id,oldName,newName] of list){
    const f=DriveApp.getFileById(id),cur=f.getName();
    if(cur===newName){res.skipped.push(oldName+'（すでに新名）');continue}
    if(cur!==oldName){res.skipped.push(oldName+'（今の名前が '+cur+' なので触らない）');continue}
    if(names.has(newName)){res.dup.push(oldName+' → '+newName);continue}
    f.setName(newName);names.delete(oldName);names.add(newName);res.done.push(oldName+' → '+newName);
  }
  Logger.log('変更 '+res.done.length+' 件\n'+res.done.join('\n'));
  Logger.log('重複のため変更しなかった '+res.dup.length+' 件\n'+res.dup.join('\n'));
  Logger.log('スキップ '+res.skipped.length+' 件\n'+res.skipped.join('\n'));
}
