Program Veterinary;
var i, id: Integer;

const
BandageType = $0E21;
CreatureType = $031F;
UseTracking = false;
UseAnimalLore = false;

function getId() : Cardinal;
var SL : TStringList;
i : Integer;
begin
  result := 0;
  FindDistance:= 1;
  FindType(CreatureType, Ground);
  SL := TStringList.Create;
  GetFindedList(SL);
  if SL.Count > 0 then begin
    for i := 0 to SL.Count-1 do  begin
      result := StrtoInt('$'+SL[i]);
      break;
    end;
  end;
  FindDistance:= 1;
end;

{$Include 'all.inc'}

Begin
  FindDistance:= 1;
  SetARStatus(true);
  AutoMenu('(any)','(any)');
  while true do begin
    WaitConnection(2000);
    CheckDead;
    Hungry(1,ground);
    id := getId();
    for i := 0 to 3 do begin
      WaitConnection(2000);
      if dead then break;
      if TargetPresent then CancelTarget;
      if (findtype(BandageType, ground) > 0) then begin
        WaitTargetObject(id);
        UseObject(finditem);
        Wait(3500);
      end else begin
        AddToSystemJournal('No bandages!');
      end;
    end;
    WaitConnection(2000);
    if dead then continue;
    if UseTracking then begin
      useskill('Tracking');
      wait(2000);
    end else if UseAnimalLore then begin
      if TargetPresent then CancelTarget;
      Waittargetobject(id);
      useskill('Animal Lore');
      wait(2000);
    end;
  end;
end.