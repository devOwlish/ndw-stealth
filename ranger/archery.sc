Program Archery;

Const
WeaponBoxId = $672DD440; //сундук с луками
AnymalLoreId = $002A6E90; //айди на ком качать энимал лор
EnemyId = $0083D4D8; //по ком стрелять
WeaponType = $13B2; //тип оружия
ArrowType = $0F3F; //тип стрел
KindlingType = $0DE1; //тип щепок
UseTracking = false; //должен ли юзать трекинг
UseCamping = false; //должен ли юзать кемпинг
UseAnimalLore = false; //должен ли юзать анимал лор

MinHP=50; // минимальный процент хп когда снимать атаку

{$Include 'all.inc'}

procedure applySkill;
var j: Integer;
begin
  WaitConnection(2000);
  if dead then exit;
  if UseTracking then begin
    useskill('Tracking');
  end else if UseAnimalLore then begin
    if TargetPresent then CancelTarget;
    Waittargetobject(AnymalLoreId);
    useskill('Animal Lore');
  end;
  if UseCamping then begin
    for j:= 0 to 1 do begin
      WaitConnection(2000);
      if dead then exit;
      FindType(KindlingType, $0000);
      if FindCount > 0 then begin
        useobject(finditem);
      end;
      wait(5250);
    end;
  end else begin
    wait(10500);
  end;
end;

Begin
  SetARStatus(true);
  AutoMenu('(any)','(any)');
  while true do begin
    WaitConnection(2000);
    CheckDead;
    hungry(1,ground);
    attack(EnemyId);
    WaitConnection(2000);
    while not dead and ((GetHP(EnemyId) * 100.0 / GetMaxHP(EnemyId)) < MinHp) do begin
      //wait and use skills only
      AddToSystemJournal('Low target HP, waiting...');
      disarm;
      applySkill;
    end;
    //check weapon
    WaitConnection(2000);
    if dead then continue;
    if (ObjAtLayer(RhandLayer) = 0) then begin
      useobject(backpack);
      wait(1500);
      WaitConnection(2000);
      if (findtype(WeaponType, backpack) > 0) then begin
        //get weapon from pack
        Equip(RhandLayer, finditem);
        wait(1000);
      end else begin
        //get weapon from chest
        WaitConnection(2000);
        useobject(WeaponBoxId);
        wait(1500);
        WaitConnection(2000);
        if dead then continue;
        if (findtype(WeaponType, WeaponBoxId) > 0) then begin
          Equip(RhandLayer, finditem);
        end else begin
          AddToSystemJournal('No weapons, disconnecting...');
          SetARStatus(false);
          Disconnect;
          exit;
        end;
      end;
    end;
    //check arrows
    WaitConnection(2000);
    if dead then continue;
    if (GetQuantity(FindType(ArrowType,backpack)) <= 100) then begin
      if (GetQuantity(FindType(ArrowType,ground)) > 0) then  begin
        AddToSystemJournal('There are ' + IntToStr(FindFullQuantity) + ' arrows left.');
        Grab(FindType(ArrowType,ground), 500);
      end else begin
        AddToSystemJournal('No arrows, disconnecting...');
        SetARStatus(false);
        Disconnect;
        exit;
      end;
    end;
    //use skills
    applySkill;
  end;
End.