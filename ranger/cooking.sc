Program Cooking;

const
RawFishSteaks = $097A;
FishSteaks    = $097B;
AmountToDrop  = 100; { ?????? ?? ??????? ???????? ???????, ?? ?????????? ??????? - ????? ?????????? ??????? ??? ?? ??? }
SteaksAmount  = 12;  {possible values: 1, 3(50), 4(70), 6(90), 9(115), 12(130), 15}


useTracking   = true;
useCamping    = true;

var
TrackTimer: Cardinal;

{$Include 'all.inc'}

procedure CheckRawFishSteaks;
begin
If GetQuantity(FindType(RawFishSteaks,BackPack)) < SteaksAmount Then
  begin
  If FindType(RawFishSteaks,Ground) > 0 Then
    begin
    Grab (FindItem, 300);
    wait (500);
    CheckLag (10000);
    FindType(RawFishSteaks,Ground);
    AddToSystemJournal('Raw fishsteaks left: '+IntToStr(FindFullQuantity));
    end
  else
    begin
    AddToSystemJournal('Run out of raw fish');
    wait (600000);
    end;
  end;
end;

procedure DropFishSteaks;
begin
  While FindType(FishSteaks,backpack) > AmountToDrop Do
    begin
    Stack(FishSteaks,$0000);
    wait(500);
    checklag (10000);
    FindType(FishSteaks,Ground);
    AddToSystemJournal('Already cooked fishsteaks: '+IntToStr(FindFullQuantity));
    wait(200);
    Hungry(1,-1);
    wait(500);
    end;
end;

procedure Tracking;
begin
  If (GetTickCount > TrackTimer + (1 * 10 * 1000)) Then Begin
    CheckSave;
    if MenuHookPresent = True then CancelMenu;
    WaitMenu('Select','(last)');
    UseSkill('Tracking');
    wait (300);
    WaitMenu('Select','(last)');
    wait (1000);
    TrackTimer := GetTickCount;

    CloseMenu;
    CancelMenu;
    if MenuHookPresent = True then CancelMenu;
  End;
end;

procedure Camping;
begin
  FindType($0DE1,Ground);
  If FindCount > 0 Then
    Begin
    Wait(140);
    UseObject(FindItem);
    Wait(700);
    End;
end;

procedure MakeSteaks;
begin
While GetQuantity(FindType(RawFishSteaks,BackPack)) >= SteaksAmount Do
  begin
    if useTracking then Tracking;
    if useCamping then Camping;
    wait(100);

    if (SteaksAmount < 3) then
      begin
       AutoMenu('What do you want to make?','cooked fishsteak');
      end
      else
      begin
       AutoMenu('What do you want to make?','cooked fishsteak (' + IntToStr(SteaksAmount) + ')');
      end;

    Useobject(findtype(RawFishSteaks,backpack));
    WaitJournalLine(Now,'You burned|You create|You must|You put|You can', 10000);
    wait(100);
    CloseMenu;
    CancelMenu;
    if MenuHookPresent = True then CancelMenu;
  end;
end;

// -------------

BEGIN
  SetARStatus (True);
  SetPauseScriptOnDisconnectStatus(True);

  while not Dead Do
  begin
    while not Connected Do
    begin
      wait(10000);
    end;

    begin
      CheckLag(30000);
      DropFishSteaks;
      CheckRawFishSteaks;
      MakeSteaks;
    end;
  end;
END.