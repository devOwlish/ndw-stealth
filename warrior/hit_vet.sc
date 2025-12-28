Program MacefightingAndAnatomy;
var i, id: Integer;

Const
WeaponBoxId = $67B4E19A;
WeaponType = $13F9;
MinHP=70;

{$Include 'all.inc'}

function getId() : Cardinal;
var SL : TStringList;
i : Integer;
begin
  result := 0;
  FindDistance:= 2;
  FindType($031F,Ground);
  SL := TStringList.Create;
  GetFindedList(SL);
  if SL.Count > 0 then begin
    for i := 0 to SL.Count-1 do  begin
      result := StrtoInt('$'+SL[i]);
      break;
    end;
  end;
  FindDistance:= 2;
end;

Begin
  SetARStatus(true);
  while(not dead) do begin
    WaitConnection(2000);
    CheckSave;
    id := getId();
    while (id = 0) do begin
      i := i + 1;
      if(i > 20) then begin
        i := 0;
        hungry(1,ground);
      end;
      useskill('Anatomy');
      waittargetobject(id);
      wait(10000);
    end;
    i := i + 1;
    if(i > 20) then begin
      hungry(1,ground);
      useskill('Anatomy');
      waittargetobject(id);
      if(GetStam(self) < 10) then
      begin
        if(findtype($0F0B, ground) > 0)
        then begin
          useobject(finditem);
          wait(500);
          stack($0F0E, $0000);
        end;
      end;
      i := 0;
    end;
    if(GetHP(id) = 0) then begin
      useskill('Anatomy');
      waittargetobject(id);
      wait(10000);
    end;
    while not dead and ((GetHP(id) * 100.0 / GetMaxHP(id)) < MinHp) do begin
      //wait and use skills only
      disarm;
      useskill('Anatomy');
      waittargetobject(id);
      wait(10000);
      hungry(1,ground);
    end;
    attack(id);
    //check weapon
    WaitConnection(2000);
    CheckSave;
    if (ObjAtLayer(LhandLayer) = 0) then begin
      if (GetDistance(WeaponBoxId) > 2) then begin
        SetARStatus(false);
        Disconnect;
        exit;
      end;
      useobject(WeaponBoxId);
      wait(1000);
      if (findtype(WeaponType, backpack) > 0) then begin
        Equip(LhandLayer, finditem);
      end else if (findtype(WeaponType, WeaponBoxId) > 0) then begin
        Equip(LhandLayer, finditem);
      end else begin
        SetARStatus(false);
        Disconnect;
        exit;
      end;
    end;
    wait(1000);
  end;
End.