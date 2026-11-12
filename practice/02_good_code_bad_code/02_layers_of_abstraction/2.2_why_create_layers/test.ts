// ---
// title: practice/02_good_code_bad_code/02_layers_of_abstraction/2.2_why_create_layers/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { GameSoundManager, AudioPlayer } from "./main";
import assert from "assert";
const mgr = new GameSoundManager(new AudioPlayer());
assert.ok(mgr.playExplosion().includes("explosion.wav"));
console.log("PASS: 2.2 Test");
