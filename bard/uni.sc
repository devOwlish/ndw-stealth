Program Universal_02;

const
  NeedSkillName = 'Peacemaking';  {Copy and Paste}
  { Begging, Taste Identification, Herding, Peacemaking, Enticement,
    Provocation, Cartography, Musicianship }

type
  Bard = record
    name: String;
    value: Extended;
    world: Integer;
  end;

{$Include 'all.inc'}

var
  creature_type: array of Word;
  creature_name: array of string;
  item_type: array of Word;
  chest_type: Word;

  Creature: Cardinal;
  Item, Chest: Cardinal;

  ResultCreature: String;
  nameCreature: string;
  idCreature, idItem: string;

  distanceCreature, ActionDistance: Integer;
  life_Creature: Integer;

  ct, cn: Integer;
  it: Integer;
  a, b, i, e, h, l: Integer;

  Bard_Level: Integer;
  skill: array [1..8] of Bard;
  SummSkill, SummSkill2, ToNext: Extended;

  names, items, creatures, item_present, creature_present: Boolean;

function timer(var acttimer: Integer; actafter: Integer): Boolean;
begin
  Result := False;
  acttimer := acttimer + 1;

  if acttimer >= actafter then
  begin
    acttimer := 0;
    Result := True;
  end;
end;

procedure OpenBox(ObjID: Cardinal);
var
  flag: Boolean;
begin
  flag := False;
  UseObject(ObjID);

  while (LastContainer <> ObjID) do
    Wait(10);

  while (FindType($FFFF, ObjID) = 0) do
  begin
    if not flag then
      flag := True;

    Wait(10);
  end;

  AddToSystemJournal('The Container is opened.');
end;

procedure GetLevel(SummSkillValue: Extended);
begin
  if (SummSkillValue < 600) then Bard_Level := 0;
  if (SummSkillValue >= 600) and (SummSkillValue < 720) then Bard_Level := 1;
  if (SummSkillValue >= 720) and (SummSkillValue < 840) then Bard_Level := 2;
  if (SummSkillValue >= 840) and (SummSkillValue < 960) then Bard_Level := 3;
  if (SummSkillValue >= 960) and (SummSkillValue < 1080) then Bard_Level := 4;
  if (SummSkillValue >= 1080) and (SummSkillValue < 1200) then Bard_Level := 5;
  if (SummSkillValue = 1200) then Bard_Level := 6;

  ToNext := 0;

  if (Bard_Level = 0) then
  begin
    ToNext := 600 - SummSkillValue;
  end
  else
  begin
    if (Bard_Level = 1) then
    begin
      ToNext := 720 - SummSkillValue;
    end
    else
    begin
      if (Bard_Level = 2) then
      begin
        ToNext := 840 - SummSkillValue;
      end
      else
      begin
        if (Bard_Level = 3) then
        begin
          ToNext := 960 - SummSkillValue;
        end
        else
        begin
          if (Bard_Level = 4) then
          begin
            ToNext := 1080 - SummSkillValue;
          end
          else
          begin
            if (Bard_Level = 5) then
            begin
              ToNext := 1200 - SummSkillValue;
            end
            else
            begin
              if (Bard_Level = 6) then
                ToNext := 0;
            end;
          end;
        end;
      end;
    end;
  end;
end;

procedure SetupSkills;
begin
  skill[1].name := 'Begging';
  skill[1].world := 1;
  skill[1].value := GetSkillValue(skill[1].name);

  skill[2].name := 'Taste Identification';
  skill[2].world := 2;
  skill[2].value := GetSkillValue(skill[2].name);

  skill[3].name := 'Herding';
  skill[3].world := 3;
  skill[3].value := GetSkillValue(skill[3].name);

  skill[4].name := 'Peacemaking';
  skill[4].world := 4;
  skill[4].value := GetSkillValue(skill[4].name);

  skill[5].name := 'Enticement';
  skill[5].world := 5;
  skill[5].value := GetSkillValue(skill[5].name);

  skill[6].name := 'Provocation';
  skill[6].world := 6;
  skill[6].value := GetSkillValue(skill[6].name);

  skill[7].name := 'Cartography';
  skill[7].world := 7;
  skill[7].value := GetSkillValue(skill[7].name);

  skill[8].name := 'Musicianship';
  skill[8].world := 8;
  skill[8].value := GetSkillValue(skill[8].name);

  SummSkill :=
    skill[1].value + skill[2].value + skill[3].value + skill[4].value +
    skill[5].value + skill[6].value + skill[7].value + skill[8].value;

  SummSkill2 :=
    Trunc(skill[1].value) + Trunc(skill[2].value) + Trunc(skill[3].value) + Trunc(skill[4].value) +
    Trunc(skill[5].value) + Trunc(skill[6].value) + Trunc(skill[7].value) + Trunc(skill[8].value);

  GetLevel(SummSkill2);
end;

procedure InitWaiting;
begin
  if Bard_Level = 0 then Wait(13000);
  if Bard_Level = 1 then Wait(10000);
  if Bard_Level = 2 then Wait(8000);
  if Bard_Level = 3 then Wait(7000);
  if Bard_Level = 4 then Wait(6000);
  if Bard_Level = 5 then Wait(5000);
  if Bard_Level = 6 then Wait(4000);
end;

procedure ressurrect;
begin
  if dead then
  begin
    AddToSystemJournal('Dead. Waiting for the resurrection...');

    while dead do
    begin
      WaitConnection(3000);

      if (WarMode = false) then
        SetWarMode(true);

      CheckSave;
      Wait(1000);
      WaitGump('1');
      SetWarMode(true);
    end;

    UOSay('Heal');

    if TargetPresent then
      CancelTarget;

    while CountEx($2006, $FFFF, Ground) > 0 do
    begin
      if dead then Exit;

      UseObject(FindType($0F51, BackPack));
      WaitTargetGround($2006);
      Wait(2000);

      if dead then Exit;
    end;

    if dead then Exit;

    hungry(1, Ground);
    Wait(500);
    UOSay('Thank you.');

    if dead then Exit;

    AddToSystemJournal('Live. Resurrected.');
  end;
end;

procedure get_item;
var
  GetItem: Cardinal;
begin
  if item_present = False then
  begin
    AddToSystemJournal('No items found in your backpack.');

    FindDistance := 1;
    chest_type := $0E42;

    FindType(chest_type, Ground);

    if FindCount > 0 then
    begin
      Chest := FindItem;
      OpenBox(Chest);
    end
    else
    begin
      AddToSystemJournal('Chest is not found.');
      Wait(10000);
    end;

    for it := 0 to (GetArrayLength(item_type) - 1) do
    begin
      if FindType(item_type[it], Chest) > 0 then
      begin
        GetItem := FindItem;
        MoveItem(GetItem, 1, BackPack, 0, 0, 0);
        Wait(2000);

        AddToSystemJournal(
          'Remaining ' + IntToStr(FindCount) +
          ' items such as $' + IntToHex(GetType(GetItem), 4) + '.'
        );
      end;
    end;

    AddToSystemJournal('Items were taken.');
    FindDistance := ActionDistance;
  end;
end;

procedure HerdThis;
var
  atime: TDateTime;
  CrookType: Word;
  Crook: Cardinal;
begin
  CrookType := $0E81;
  FindType(CrookType, BackPack);
  Crook := FindItem;

  atime := Now;

  if TargetPresent then
    CancelTarget;

  UseObject(Crook);
  CheckSave;

  WaitTargetObject(Creature);
  WaitJournalLine(Now, 'You cant seem|Where do you|I am already', 15000);

  a := InJournalBetweenTimes('You cant seem|I am already', atime, Now);
  b := InJournalBetweenTimes('Where do you', atime, Now);

  if (a >= 0) then Exit;

  if (b >= 0) then
  begin
    WaitTargetObject(Creature);
    CheckSave;
    Wait(10000);
  end;
end;

function PeaceMan: Boolean;
var
  atime: TDateTime;
begin
  get_item;
  atime := Now;

  UseSkill('Peacemaking');
  Wait(1000);
  CheckSave;

  if TargetPresent = True then
    CancelTarget;

  a := InJournalBetweenTimes('I am already performing another action', atime, Now);

  if (a >= 0) then
  begin
    Result := PeaceMan;
  end
  else
  begin
    InitWaiting;
  end;
end;

procedure EnticeAction;
var
  etime: TDateTime;
begin
  etime := Now;

  if TargetPresent then
    CancelTarget;

  UseSkill('Enticement');
  WaitTargetObject(Creature);
  CheckSave;

  WaitJournalLine(
    Now,
    'seems enticed by the music|Your music doesnt seem|Seems already under influence|I am already',
    15000
  );

  CheckSave;
  a := InJournalBetweenTimes('I am already', etime, Now);

  if (a >= 0) then
  begin
    Wait(1000);
    CheckSave;
    Exit;
  end;

  InitWaiting;
end;

procedure ProvokeAction;
var
  ptime: TDateTime;
begin
  ptime := Now;

  if TargetPresent then
    CancelTarget;

  CheckSave;
  UseSkill('Provocation');
  CheckSave;

  WaitTargetObject(Creature);
  WaitJournalLine(
    Now,
    'Select a target to provoke this onto|You enrage|You provoke|I am already',
    15000
  );

  a := InJournalBetweenTimes('You enrage|I am already', ptime, Now);
  b := InJournalBetweenTimes('Select a target to provoke this onto', ptime, Now);

  if (a >= 0) then
  begin
    InitWaiting;
    CheckSave;
  end;

  if (b >= 0) then
  begin
    WaitTargetSelf;
    CheckSave;
    InitWaiting;
  end;
end;

procedure MoveMakedMap;
var
  TrashType: Word;
  Trash: Cardinal;
begin
  TrashType := $0E77;
  FindType(TrashType, Ground);
  Trash := FindItem;

  while CountEx($14EC, $FFFF, BackPack) > 0 do
  begin
    CheckSave;
    MoveItems(BackPack, $14EC, $FFFF, Trash, 0, 0, 0, 1000);

    if dead then Exit;
  end;
end;

function MakeMap: Boolean;
var
  ch: string;
  MapTime: TDateTime;
begin
  MapTime := Now;

  UseSkill('Cartography');
  WaitTargetGround($14EB);

  if TargetPresent = True then
    CancelTarget;

  ch := '(1)';

  if (GetSkillValue('Cartography') >= 70) and (GetSkillValue('Cartography') < 100) then ch := '(2)';
  if (GetSkillValue('Cartography') >= 100) and (GetSkillValue('Cartography') < 125) then ch := '(3)';
  if (GetSkillValue('Cartography') >= 125) then ch := '(4)';

  AutoMenu('create', ch);

  WaitJournalLine(Now, 'You must wait|You successfully|You are not familiar', 3000);

  a := InJournalBetweenTimes('You must wait', MapTime, Now);
  b := InJournalBetweenTimes('You successfully|You are not familiar', MapTime, Now);

  if (a >= 0) then
  begin
    Result := False;
    Wait(2000);
    Exit;
  end;

  if (b >= 0) then
  begin
    Result := True;
    Wait(10000);
  end;

  if timer(e, 10) then
    AddToSystemJournal('Maps: ' + IntToStr(CountEx($14EB, $FFFF, Ground)) + '!');
end;

function UseActionToItem: Boolean;
var
  ItTime: TDateTime;
begin
  ItTime := Now;

  UseSkill(NeedSkillName);
  WaitTargetObject(Item);
  Wait(1000);

  if TargetPresent = True then
    CancelTarget;

  a := InJournalBetweenTimes(
    'You must wait to perform another action|I am already performing another action',
    ItTime,
    Now
  );

  if (a >= 0) then
  begin
    Result := UseActionToItem;
    Wait(500);
    Exit;
  end
  else
  begin
    Wait(7000);
  end;
end;

function UseActionToCreature: Boolean;
var
  CrTime: TDateTime;
begin
  CrTime := Now;

  UseSkill(NeedSkillName);
  WaitTargetObject(Creature);
  Wait(1000);

  if TargetPresent = True then
    CancelTarget;

  a := InJournalBetweenTimes(
    'You must wait to perform another action|I am already performing another action',
    CrTime,
    Now
  );

  if (a >= 0) then
  begin
    Result := UseActionToCreature;
    Wait(500);
    Exit;
  end
  else
  begin
    Wait(7000);
  end;
end;

procedure SkillAction(sa: Integer);
begin
  if (sa = 1) then
  begin
    UseActionToCreature;
    if dead then Exit;
  end
  else if (sa = 2) then
  begin
    UseActionToItem;
    if dead then Exit;
  end
  else if (sa = 3) then
  begin
    HerdThis;
    if dead then Exit;
  end
  else if (sa = 4) then
  begin
    PeaceMan;
    if dead then Exit;
  end
  else if (sa = 5) then
  begin
    EnticeAction;
    if dead then Exit;
  end
  else if (sa = 6) then
  begin
    ProvokeAction;
    if dead then Exit;
  end
  else if (sa = 7) then
  begin
    MakeMap;
    MoveMakedMap;
  end
  else if (sa = 8) then
  begin
    UseObject(Item);
    Wait(1800);
  end
  else
  begin
    AddToSystemJournal('Script Error.');
    Wait(10000);
  end;
end;

procedure get_info_from_creatures_with_name;
begin
  for cn := 0 to (GetArrayLength(creature_name) - 1) do
  begin
    if (Pos(creature_name[cn], GetName(Creature)) <> 0) then
    begin
      CheckSave;

      idCreature := IntToHex(Creature, 8);
      nameCreature := GetName(Creature);
      distanceCreature := GetDistance(Creature);
      life_Creature := Round(100 * GetHP(Creature) / GetMaxHP(Creature));

      ResultCreature := IntToStr(life_Creature);

      AddToSystemJournal(
        nameCreature + ', $' + idCreature +
        ', Distance: ' + IntToStr(distanceCreature) +
        ', Life: ' + ResultCreature + '%'
      );

      Wait(100);
      Ignore(Self);

      if dead then Exit;

      SkillAction(i);
    end;
  end;
end;

procedure get_info_from_creatures_without_name;
begin
  CheckSave;

  idCreature := IntToHex(Creature, 8);
  nameCreature := GetName(Creature);
  distanceCreature := GetDistance(Creature);
  life_Creature := Round(100 * GetHP(Creature) / GetMaxHP(Creature));

  ResultCreature := IntToStr(life_Creature);

  AddToSystemJournal(
    nameCreature + ', $' + idCreature +
    ', Distance: ' + IntToStr(distanceCreature) +
    ', Life: ' + ResultCreature + '%'
  );

  Wait(100);
  Ignore(Self);

  if dead then Exit;

  SkillAction(i);
end;

procedure get_info_from_creatures;
begin
  creature_present := False;

  for ct := 0 to (GetArrayLength(creature_type) - 1) do
  begin
    repeat
      while FindType(creature_type[ct], Ground) <> 0 do
      begin
        if isNPC(FindItem) then
        begin
          creature_present := True;
          Creature := FindItem;

          if (names = True) then get_info_from_creatures_with_name;
          if (names = False) then get_info_from_creatures_without_name;
        end;

        Ignore(Creature);
      end;

      while not Connected do
        Wait(2000);

    until True;

    IgnoreReset;
  end;

  if creature_present = False then
  begin
    AddToSystemJournal('No Creature found. Waiting...');
    Wait(10000);
  end;
end;

function GetItemName(ItemId: Cardinal): string;
var
  ss: string;
  chk: Boolean;
  ind: Integer;
  startime: TDateTime;
begin
  WaitConnection(3000);

  chk := False;
  ind := 0;

  while connected and not chk do
  begin
    if dead then Exit;

    startime := Now;
    ClickOnObject(Item);

    repeat
      Wait(50);
      ind := ind + 1;
      if dead then Exit;
    until (InJournalBetweenTimes('You see:', startime, Now) <> -1) or (ind >= 200);

    if ind >= 200 then
      ind := 0
    else
      chk := True;

    if chk = True then
      ind := LineIndex;

    CheckSave;
  end;

  ss := Journal(ind);
  Result := Copy(ss, 9, Length(ss));
end;

procedure get_info_from_items;
begin
  item_present := False;

  for it := 0 to (GetArrayLength(item_type) - 1) do
  begin
    repeat
      if dead then Exit;

      while FindType(item_type[it], BackPack) > 0 do
      begin
        item_present := True;

        if creatures = True then Exit;

        Item := FindItem;
        CheckSave;

        idItem := IntToHex(Item, 8);

        AddToSystemJournal(
          GetItemName(Item) + ', $' + idItem +
          ', Quantity:' + IntToStr(Count(GetType(Item)))
        );

        if dead then Exit;

        SkillAction(i);
        Wait(100);
        Ignore(Item);
      end;

    until True;

    IgnoreReset;
  end;

  if item_present = False then
    get_item;
end;

Begin
  {--------SET UP WORLD BEGIN------------------------------}
  AddToSystemJournal('Scripts for the Bard skills [Universal], Crafted by Mary © for -=New Dream World=- shard.');

  SetARStatus(True);
  OpenBox(BackPack);
  SetupSkills;

  for i := 1 to 8 do
  begin
    if (skill[i].name = NeedSkillName) then
    begin
      AddToSystemJournal(
        'Uploading the outside world for the skill ' + skill[i].name +
        ', him value: ' + FloatToStrF(skill[i].value, ffGeneral, 4, 1) + '.'
      );
      AddToSystemJournal('Summ Skill: ' + FloatToStrF(SummSkill, ffGeneral, 4, 1));
      AddToSystemJournal('Bard ' + IntToStr(Bard_Level) + ' level');
      AddToSystemJournal(FloatToStrF(ToNext, ffGeneral, 4, 0) + ' to next');

      if (skill[i].world = 1) then
      begin
        creatures := True;
        names := True;
        ActionDistance := 5;
        FindDistance := ActionDistance;

        creature_type := [$0191, $0190, $0018, $0032, $0011, $0021, $0055, $002D, $0029, $002A];
        creature_name := [
          'peacemaker', 'paladin', 'beggar', 'warrior', 'mage', 'Alchemist', 'Provisioner',
          'Bowyer', 'Blacksmith', 'Tinker', 'Carpentner', 'Fisherman', 'butcher', 'Farmer',
          'baker', 'LeatherWorker', 'Scribe', 'jeweler', 'Armorer', 'Innkeeper', 'barkeep',
          'Plaster Architect', 'Thief', 'LeatherWorker', 'Cartographer', 'Shipwright'
        ];
      end
      else if (skill[i].world = 2) then
      begin
        items := True;
        ActionDistance := 1;
        FindDistance := ActionDistance;

        item_type := [$0F0A, $1040, $097B, $09E9, $09B7, $0C77, $09EA, $1608];
      end
      else if (skill[i].world = 3) then
      begin
        creatures := True;
        names := False;
        ActionDistance := 18;
        FindDistance := ActionDistance;

        creature_type := [
          $00D0, $0005, $0006, $00D7, $00CF, $00C8, $00CC, $00E4, $00E2, $00E1,
          $0034, $00D5, $00CE, $00DC, $00D6, $00DB, $00D2, $0015, $001C, $00EA,
          $00D8, $00E9, $003E, $003B, $000C, $00DA, $007A, $00E4
        ];
      end
      else if (skill[i].world = 4) or (skill[i].world = 8) then
      begin
        items := True;
        ActionDistance := 1;
        FindDistance := ActionDistance;

        item_type := [$0EB4, $0EB3, $0EB2, $0EB1, $0E9D, $0E9C];
      end
      else if (skill[i].world = 5) or (skill[i].world = 6) then
      begin
        creatures := True;
        items := True;
        names := False;
        ActionDistance := 18;
        FindDistance := ActionDistance;

        creature_type := [
          $00D0, $0005, $0006, $00D7, $00CF, $00C8, $00CC, $00E4, $00E2, $00E1,
          $0034, $00D5, $00CE, $00DC, $00D6, $00DB, $00D2, $0015, $001C, $00EA,
          $00D8, $00E9, $003E, $003B, $000C, $00DA, $007A, $00E4
        ];

        item_type := [$0EB4, $0EB3, $0EB2, $0EB1, $0E9D, $0E9C];
      end
      else if (skill[i].world = 7) then
      begin
        items := False;
        creatures := False;
        ActionDistance := 2;
        FindDistance := ActionDistance;
      end;

      AddToSystemJournal('Done.');
    end;
  end;
  {-------SET UP WORLD END-------------------------------}

  hungry(1, -1);

  while True do
  begin
    ressurrect;

    if (WarMode = True) then
      SetWarMode(False);

    WaitConnection(2000);

    if timer(h, 20) then
    begin
      FindDistance := 2;
      hungry(1, -1);
      FindDistance := ActionDistance;
    end;

    if timer(l, 100) then
    begin
      SetupSkills;
      AddToSystemJournal(
        'Skill ' + skill[i].name + ' value now: ' +
        FloatToStrF(skill[i].value, ffGeneral, 4, 1) + '.'
      );
      AddToSystemJournal('Bard ' + IntToStr(Bard_Level) + ' level');
      AddToSystemJournal(FloatToStrF(ToNext, ffGeneral, 4, 0) + ' to next');
    end;

    if (items = True) then
      get_info_from_items;

    if (creatures = True) then
      get_info_from_creatures;

    CheckSave;

    if (skill[i].world = 7) then
      SkillAction(7);
  end;
End.