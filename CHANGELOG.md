# Changelog

## Version 1.5.8

- Cascade badge and person deletions to their authorizations, assertions, invitations, milestones, and current values ([6d431f4](https://github.com/fedora-infra/tahrir-api/commit/6d431f4))


## Version 1.5.7

- Include automated dependency updates


## Version 1.5.6

- Exclude legacy badges from rarity calculation ([020dcdd](https://github.com/fedora-infra/tahrir-api/commit/020dcdd))


## Version 1.5.5

- Introduce type hints to library modules ([3669221](https://github.com/fedora-infra/tahrir-api/commit/3669221))
- Eliminate `exists-then-get` redundant queries ([59a43f9](https://github.com/fedora-infra/tahrir-api/commit/59a43f9))
- Introduce indexes on foreign key columns ([99aa986](https://github.com/fedora-infra/tahrir-api/commit/99aa986))


## Version 1.5.4

- Add targeted query methods for assertions ([e341dff](https://github.com/fedora-infra/tahrir-api/commit/e341dff))


## Version 1.5.3

- All badges go to D tier when no assertions or users exist ([a0748d0](https://github.com/fedora-infra/tahrir-api/commit/a0748d0))
- Paginate `get_assertions_by_badge` at DB level ([2545c79](https://github.com/fedora-infra/tahrir-api/commit/2545c79))
- Add tests for `get_assertions_by_badge` ([8a1a508](https://github.com/fedora-infra/tahrir-api/commit/8a1a508))


## Version 1.5.2

- Use actual FK constraint name in cascade migration ([d8f81fe](https://github.com/fedora-infra/tahrir-api/commit/d8f81fe))


## Version 1.5.1

- Resolve branching database migration revisions ([3930aa6](https://github.com/fedora-infra/tahrir-api/commit/3930aa6))


## Version 1.5.0

- Add badge search functionality ([659fb5e](https://github.com/fedora-infra/tahrir-api/commit/659fb5e))
- Add paginated `get_persons_by_nickname` method ([498e061](https://github.com/fedora-infra/tahrir-api/commit/498e061))
- Add legacy boolean column to badges ([ccebaf6](https://github.com/fedora-infra/tahrir-api/commit/ccebaf6))
- Filter and guard by legacy status ([d3b14d3](https://github.com/fedora-infra/tahrir-api/commit/d3b14d3))
- Normalize tags into separate tables ([f385660](https://github.com/fedora-infra/tahrir-api/commit/f385660))
- Add badge rarity calculation ([5f88253](https://github.com/fedora-infra/tahrir-api/commit/5f88253))
- Add cascade delete to badge assertions ([207cc89](https://github.com/fedora-infra/tahrir-api/commit/207cc89))
- Modularise dbapi into db package ([a3a0474](https://github.com/fedora-infra/tahrir-api/commit/a3a0474))
- Replace `py39` with `py313` and `py314` in test matrix ([793f35b](https://github.com/fedora-infra/tahrir-api/commit/793f35b))
- Purge `black` in favour of `ruff` ([0bad347](https://github.com/fedora-infra/tahrir-api/commit/0bad347))
- Include automated dependency updates


## Version 1.4.3

- Add missing autocommit decorator on `expire_invitation` ([0e304f5](https://github.com/fedora-infra/tahrir-api/commit/0e304f59c174142513834821cfc25ac7b74e1272))
- Add pagination and ordering to `get_all_assertions` method ([a1fdf5c](https://github.com/fedora-infra/tahrir-api/commit/a1fdf5ca6644c98732525999ed1c4ca730b9f7b1))
- Add `delete_authorization` method with tests ([9c52221](https://github.com/fedora-infra/tahrir-api/commit/9c5222113d354ff983eb5e2311646755cdcb266c))
- Add parametrized tests for `add_authorization` method ([f2d1077](https://github.com/fedora-infra/tahrir-api/commit/f2d1077b815ccaf7963af2235db96ed5052bbc0c))
- Add test coverage for team management methods ([ff7d00a](https://github.com/fedora-infra/tahrir-api/commit/ff7d00a60f625d1d5c84017641cff28f803ec6c4))
- Add test coverage for series management methods ([f618eb1](https://github.com/fedora-infra/tahrir-api/commit/f618eb1d92b80c6280554cd73fb9d772cdaa2525))
- Include automated dependency updates


## Version 1.4.2

- Introduce method for removing erroneously awarded badges ([52d0a4e](https://github.com/fedora-infra/tahrir-api/commit/52d0a4ef6d9a38e8094b724156e692215cd7d412))
- Add update operation for badges relation ([0e4b12a](https://github.com/fedora-infra/tahrir-api/commit/0e4b12aee071bd3aa942a7091ef24a648cf0eafa))
- Add tests for update operation ([eeea65d](https://github.com/fedora-infra/tahrir-api/commit/eeea65de11abd25634d9b082c51e02178141214b))
- Allow for updating data in existing users ([df9c107](https://github.com/fedora-infra/tahrir-api/commit/df9c10740ad99fa11b5c7d87f1dd0cd6c8e1b25a))
- Add soft-delete functionality for invitations ([fbdcfb4](https://github.com/fedora-infra/tahrir-api/commit/fbdcfb47ff828085696546988c432cd5928fcfc1))
- Include automated dependency updates


## Version 1.4.1

- Let `flask_admin` peek defaults without crashing ([7d649fa](https://github.com/fedora-infra/tahrir-api/commit/7d649fa))
- Formatting ([d15063e](https://github.com/fedora-infra/tahrir-api/commit/d15063e), [eac7f75](https://github.com/fedora-infra/tahrir-api/commit/eac7f75))
- Use the changelog generator from https://github.com/fedora-infra/shared ([61bc7a6](https://github.com/fedora-infra/tahrir-api/commit/61bc7a6))
- Adjust tests for fixes in the message schemas ([fe8d898](https://github.com/fedora-infra/tahrir-api/commit/fe8d898))


## Version 1.4.0

- Don't adjust the ranks automatically after adding an assertion ([3de4f58](https://github.com/fedora-infra/tahrir-api/commit/3de4f58>))
- The `make_leaderboard()` method is public, it's used in Tahrir ([fbf1117](https://github.com/fedora-infra/tahrir-api/commit/fbf1117>))


## Version 1.3.0

- Store a user's current value for a badge in the DB ([8a79422](https://github.com/fedora-infra/tahrir-api/commit/8a79422>))
- Fix Alembic config ([8d19683](https://github.com/fedora-infra/tahrir-api/commit/8d19683>))
- Update dependencies


## Version 1.2.0

- Change the scripts to use a Flask-style config file instead of the Paste/Pyramid one ([5db2f11](https://github.com/fedora-infra/tahrir-api/commit/5db2f11>))
- Update dependencies


## Version 1.1.5

- Make `get_assertions_by_email()` case insensitive ([92084ed](https://github.com/fedora-infra/tahrir-api/commit/92084ed>))
- Add a relationship on the Person table ([98ad984](https://github.com/fedora-infra/tahrir-api/commit/98ad984>))
- Minor tests refactoring ([85a9aa1](https://github.com/fedora-infra/tahrir-api/commit/85a9aa1>))
- Don't create a sessionmaker just to set the recipient in assertions ([47eafdd](https://github.com/fedora-infra/tahrir-api/commit/47eafdd>))
- Update dependencies


## Version 1.1.4

- fix(deps): update dependency tahrir-messages to v2 ([757c4b6](https://github.com/fedora-infra/tahrir-api/commit/757c4b6>))
- chore(deps): update dependencies in lockfile ([cd735d8](https://github.com/fedora-infra/tahrir-api/commit/cd735d8>))
- chore(deps): update pre-commit hook charliermarsh/ruff-pre-commit to v0.4.8 ([6a40308](https://github.com/fedora-infra/tahrir-api/commit/6a40308>))


## Version 1.1.3

- Refactor getting the db manager from the db URI ([17dea50](https://github.com/fedora-infra/tahrir-api/commit/17dea50>))
- Update dependencies in lockfile and the ruff pre-commit hook
  ([a27cadc](https://github.com/fedora-infra/tahrir-api/commit/a27cadc>), [b45bcfa](https://github.com/fedora-infra/tahrir-api/commit/b45bcfa>))


## Version 1.1.2

- Fix the release github action ([3f1e397](https://github.com/fedora-infra/tahrir-api/commit/3f1e397>))
- `add_invitation()`: don't assume a random user if not given ([091b06f](https://github.com/fedora-infra/tahrir-api/commit/091b06f>))


## Version 1.1.1

- Improve the `populate-avatars` script ([ea1cd9d](https://github.com/fedora-infra/tahrir-api/commit/ea1cd9d>))


## Version 1.1.0

- Fix the github action to trigger on tags ([6edf093](https://github.com/fedora-infra/tahrir-api/commit/6edf093>))
- Add a column for the avatar ([0841366](https://github.com/fedora-infra/tahrir-api/commit/0841366>))
- Add a script to populate the user's avatars from FASJSON ([2d80012](https://github.com/fedora-infra/tahrir-api/commit/2d80012>))
- Convert the changelog to markdown ([ade7496](https://github.com/fedora-infra/tahrir-api/commit/ade7496>))
- Update dependencies


## Version 1.0.0

- Add tox as a test runner ([31a84c4](https://github.com/fedora-infra/tahrir-api/commit/31a84c4))
- Migrate tahrir-api from Python2 to Python3 ([1f55486](https://github.com/fedora-infra/tahrir-api/commit/1f55486))
- SQLAlchemy: explicitly declare order_by expression as text (#36) ([b6f4984](https://github.com/fedora-infra/tahrir-api/commit/b6f4984))
- Avoid configuring Session since it already is scoped and will have no effect ([a06f8cb](https://github.com/fedora-infra/tahrir-api/commit/a06f8cb))
- Add a few step to start hack on the project in development section README ([56a289d](https://github.com/fedora-infra/tahrir-api/commit/56a289d))
- Add CI with Github Actions ([05f6803](https://github.com/fedora-infra/tahrir-api/commit/05f6803))
- Explicitely convert Person to json before sending it to fedora-messaging ([bc18ba9](https://github.com/fedora-infra/tahrir-api/commit/bc18ba9))
- send fedoramessaging objects in notifications_callbacks ([5a92e20](https://github.com/fedora-infra/tahrir-api/commit/5a92e20))
- By default, don\'t include people who have opted out in `get_all_persons()` ([60f9a4c](https://github.com/fedora-infra/tahrir-api/commit/60f9a4c))
- Use Poetry ([3e0b926](https://github.com/fedora-infra/tahrir-api/commit/3e0b926))
- Use Black and Ruff ([2121f3b](https://github.com/fedora-infra/tahrir-api/commit/2121f3b))
- Use pytest rather than nose ([182ed36](https://github.com/fedora-infra/tahrir-api/commit/182ed36))
- Add pre-commit config ([0f549aa](https://github.com/fedora-infra/tahrir-api/commit/0f549aa))
- add renovate config ([00e83e4](https://github.com/fedora-infra/tahrir-api/commit/00e83e4))
- Drop zope.sqlalchemy ([63cea5b](https://github.com/fedora-infra/tahrir-api/commit/63cea5b))
- Use sqlalchemy-helpers ([83ef45c](https://github.com/fedora-infra/tahrir-api/commit/83ef45c))
- Replace `datetime.datetime.utcnow()` as is deprecated ([d985b4a](https://github.com/fedora-infra/tahrir-api/commit/d985b4a))
- Add a couple properties on Person instances ([d163926](https://github.com/fedora-infra/tahrir-api/commit/d163926))
- Replace the `__json__()` method by `as_dict()` ([c0d8702](https://github.com/fedora-infra/tahrir-api/commit/c0d8702))

## Version 0.8.1

Pull Requests

- (@sayanchowdhury) #40, Fix the version of SQLAlchemy which broke while doing the release <https://github.com/fedora-infra/tahrir-api/pull/40>

Commits

- 210aa79ae Fix the version of SQLAlchemy which broke while doing the release <https://github.com/fedora-infra/tahrir-api/commit/210aa79ae>

## Version 0.8.0

Pull Requests

- (@sayanchowdhury) #38, Changes to the dbapi and the models for the Paths <https://github.com/fedora-infra/tahrir-api/pull/38>
- \(@lubomir\) #37, Add series information to each badge <https://github.com/fedora-infra/tahrir-api/pull/37>
- \(@lubomir\) #39, Skip badges with series in populate script <https://github.com/fedora-infra/tahrir-api/pull/39>

Commits

- 00295a062 Add new models and api for the path support along with tests <https://github.com/fedora-infra/tahrir-api/commit/00295a062>
- 5d2c8aeb1 Add series dbapi along with the tests <https://github.com/fedora-infra/tahrir-api/commit/5d2c8aeb1>
- 418ba645e Add Perk dbapi along with the required tests <https://github.com/fedora-infra/tahrir-api/commit/418ba645e>
- 158797111 Use first() instead of one() <https://github.com/fedora-infra/tahrir-api/commit/158797111>
- b1fbee897 Add more api methods to the dbapi and override \_\_json\_\_ for newer methods <https://github.com/fedora-infra/tahrir-api/commit/b1fbee897>
- 00418af47 Optimize code for less queries <https://github.com/fedora-infra/tahrir-api/commit/00418af47>
- b9ddf3d8a Change Perk to Milestone <https://github.com/fedora-infra/tahrir-api/commit/b9ddf3d8a>
- 00bb414bb PEP8 fixes <https://github.com/fedora-infra/tahrir-api/commit/00bb414bb>
- b9c806e66 Add the migration scripts. <https://github.com/fedora-infra/tahrir-api/commit/b9c806e66>
- 4ec1a66b8 Update the last update when the record is updated <https://github.com/fedora-infra/tahrir-api/commit/4ec1a66b8>
- 56b2e7616 Add default values to the migration files <https://github.com/fedora-infra/tahrir-api/commit/56b2e7616>
- 1b5151371 Add script to populate series information <https://github.com/fedora-infra/tahrir-api/commit/1b5151371>
- 6ae013ea0 Skip badges with series in populate script <https://github.com/fedora-infra/tahrir-api/commit/6ae013ea0>

## Version 0.7.2

- Add a dbapi function to check if an authorization exists [d385c0435](https://github.com/fedora-infra/tahrir-api/commit/d385c0435ec92b7aabdf16aa81328075ae58882e)
- Merge pull request #34 from fedora-infra/feature/authorization-exists-check [0a263218f](https://github.com/fedora-infra/tahrir-api/commit/0a263218f37fb46aaced43b3baf42eea3255cff0)
- add badge_name_to_id function in dbapi [f4c2e7ba9](https://github.com/fedora-infra/tahrir-api/commit/f4c2e7ba9d6254ac13f9d9ccf18c99b2abe6137b)
- let\'s put the badge_name_to_id function in util.py [a231489d6](https://github.com/fedora-infra/tahrir-api/commit/a231489d6edaa8c2796462224cff0e8253db3653)
- Merge pull request #35 from fedora-infra/feature/badge-name-to-id [c2ac5a07b](https://github.com/fedora-infra/tahrir-api/commit/c2ac5a07b505eb2424da84914d095474c30d79a6)
- 0.7.1 [1d47ca897](https://github.com/fedora-infra/tahrir-api/commit/1d47ca8976300614f90c2334e4c1c3d2e81a5441)
- 0.7.1 [f1712f527](https://github.com/fedora-infra/tahrir-api/commit/f1712f52722d4afc61d8dcdb66f859e6f194cc3c)

## Version 0.7.0

- Add a column to optionally associate stls with a badge. [91a8353c4](https://github.com/fedora-infra/tahrir-api/commit/91a8353c41e7851f415062e2b52a42efafae8535)
- Merge pull request #33 from fedora-infra/feature/stls [2082a782c](https://github.com/fedora-infra/tahrir-api/commit/2082a782c1b93152f04ae6eb27cdd0f5fb85a005)

## Version 0.6.1

- Allow initialize_tahrir_db to be run on openshift. [2816dd57d](https://github.com/fedora-infra/tahrir-api/commit/2816dd57de8dc788958c096274decc290ece3149)
- Look for OPENSHIFT_APP_NAME instead. [fbc8f8bd5](https://github.com/fedora-infra/tahrir-api/commit/fbc8f8bd591b52201295139a99ac3a59f788774a)
- Support postgres as well as mysql. [81699e3e0](https://github.com/fedora-infra/tahrir-api/commit/81699e3e0c29bedf25cb8cdb88a990117e1f5f4e)
- Merge pull request #32 from fedora-infra/feature/openshiftery [63047fba3](https://github.com/fedora-infra/tahrir-api/commit/63047fba35da889a71b4736afe2f6c8cdcd92178)

## Version 0.6.0

- Add a new field to optionally track the originating event for a badge. [992b3d702](https://github.com/fedora-infra/tahrir-api/commit/992b3d7027f8cac82ba0a4c5cdfb07bd186fa25f)
- Actually check that the link got stuck in the db. [13694c6af](https://github.com/fedora-infra/tahrir-api/commit/13694c6af0ea1feb38717cb095bb99192bb4dff9)
- Merge pull request #31 from fedora-infra/feature/tracking [e77a7ae74](https://github.com/fedora-infra/tahrir-api/commit/e77a7ae74d283d9f815d0e0cbdffd82ace340fbf)

## Version 0.5.1

- Change API to be consistent in allowing email for add_invitation [26b68e1c3](https://github.com/fedora-infra/tahrir-api/commit/26b68e1c3013ce4407fd6fc75b0a8f67d81c991e)
- Merge pull request #30 from fedora-infra/feature/admin-revamp [394f605de](https://github.com/fedora-infra/tahrir-api/commit/394f605de6a1c9d7a8eeab9e4296caaf3dac0c4f)

## Version 0.5.0

- Add an authz table. [72e60c0b0](https://github.com/fedora-infra/tahrir-api/commit/72e60c0b0d36c7b868c83d9d847068fd88bb6981)
- pep8. [95b9c69f2](https://github.com/fedora-infra/tahrir-api/commit/95b9c69f2a42e71759620655ce1b64e0e8a68cff)
- Add a method for checking evaluating authorization. [c52b4589b](https://github.com/fedora-infra/tahrir-api/commit/c52b4589b278e4a88f47671fb796b68e5b18e0ac)
- Add an add_authorization api func. [dd40ba9f5](https://github.com/fedora-infra/tahrir-api/commit/dd40ba9f533eabdb05bd1fb516904a54a5a22db7)
- Fix the authorized check. [d42cb2bb5](https://github.com/fedora-infra/tahrir-api/commit/d42cb2bb5b619da07d8b17b271dc9c5162e6f4de)
- Use utcnow, not tz now. [a26c2c374](https://github.com/fedora-infra/tahrir-api/commit/a26c2c374bc0c4f21512b1f051c56def3994dec9)
- Use python-arrow to return a relative date for expiration. [a6afe7bb1](https://github.com/fedora-infra/tahrir-api/commit/a6afe7bb1412edfe1c9adb22982851d2ea607053)
- Replace a few more instances of .now with .utcnow. [d9c952b10](https://github.com/fedora-infra/tahrir-api/commit/d9c952b1006c6a7e4739772be9709685bc905b3a)
- Merge pull request #29 from fedora-infra/feature/authz [12694a509](https://github.com/fedora-infra/tahrir-api/commit/12694a509180dd76a4cf3823c46f5177ac8b7c32)

## Version 0.4.2

- Make sqlalchemy version explicit. [68e3f5822](https://github.com/fedora-infra/tahrir-api/commit/68e3f5822b6759f12c02730277d6ca1b9683df1c)

## Version 0.4.1

- PEP8 Guideline in: dbapi.py [d33ec07f4](https://github.com/fedora-infra/tahrir-api/commit/d33ec07f43b60a5f3365ae6c50f199ccc7b644dc)
- Import don\'t use in model.py [1a1d21149](https://github.com/fedora-infra/tahrir-api/commit/1a1d21149f6d601145208f1356e21b5662989667)
- PEP8 Guideline in: uitls.py [b9768c95a](https://github.com/fedora-infra/tahrir-api/commit/b9768c95a0dba257879cb985b5deb805a33594ae)
- Add import pprint in script initializedb.py [78c40ee65](https://github.com/fedora-infra/tahrir-api/commit/78c40ee655a192ebfa20613374721fd8c3575608)
- Add again Person.opt_out == False [07376fce7](https://github.com/fedora-infra/tahrir-api/commit/07376fce7abc622e6c4543c945b716b8a56452b2)
- Merge pull request #23 from yograterol/develop [fd808bbac](https://github.com/fedora-infra/tahrir-api/commit/fd808bbac46c5eb8dfd9e38d3e67af1edfd8e1ce)
- users with same amount of badges share rank [71fad32db](https://github.com/fedora-infra/tahrir-api/commit/71fad32db0a7a71c5610b150b084781b6cf05144)
- fix \"overtaking\" when updating a person\'s rank [c042ce583](https://github.com/fedora-infra/tahrir-api/commit/c042ce583dc6cbc76884346f640dd1fd4bbd8acc)
- update tied rank unit tests [6d0066865](https://github.com/fedora-infra/tahrir-api/commit/6d006686556dd1154f46fa9c36cd474887dad6f7)
- fix SA unicode warning in unit tests [ffa90dff1](https://github.com/fedora-infra/tahrir-api/commit/ffa90dff159836fb6e1b6f471bbd87a0da613df0)
- appease pep8 [1a1fab0e8](https://github.com/fedora-infra/tahrir-api/commit/1a1fab0e85e51fb48be0457002ee29dc4a3496ba)
- Merge pull request #27 from nphilipp/develop [70d94bb82](https://github.com/fedora-infra/tahrir-api/commit/70d94bb826e23ddfcad92032db772ee3ab01b396)
- Send the badge id along with fedmsg. [0e5f15ae4](https://github.com/fedora-infra/tahrir-api/commit/0e5f15ae4d359405c0a64dd350e3f3bd4c8818e7)
- Tests for fedmsg badge_id. [d4ae91108](https://github.com/fedora-infra/tahrir-api/commit/d4ae91108aba00c576919b10574d5b76ab0ca659)
- Merge pull request #28 from fedora-infra/feature/badge-id-for-fedmsg [c018245c5](https://github.com/fedora-infra/tahrir-api/commit/c018245c517a1aab1b4a4a8598a2cba3b7621e2d)

## Version 0.4.0

- Watch out for the other \'person\' in the scope. [de8efd36f](https://github.com/fedora-infra/tahrir-api/commit/de8efd36f3140417030a0e6733c5815562bdf764)
- Preserve order here. [306da8eec](https://github.com/fedora-infra/tahrir-api/commit/306da8eec0139f8ba003709172ef0069c43a0147)
- Merge pull request #20 from fedora-infra/feature/person-scope [0c023d474](https://github.com/fedora-infra/tahrir-api/commit/0c023d474161938ee4aec371334b5750e94f2bbc)
- Pull in the ordereddict on py2.6. [4700ef8af](https://github.com/fedora-infra/tahrir-api/commit/4700ef8af2e338147cdcf27aecabaf8ca66999ed)
- Merge pull request #21 from fedora-infra/feature/preserve_leaderboard_order [abc5299ff](https://github.com/fedora-infra/tahrir-api/commit/abc5299ff400e7b3b51b7dcf37e2037abdb5bb61)
- Add a last_login field for persons. [0e08f1501](https://github.com/fedora-infra/tahrir-api/commit/0e08f150112a86a239aca5cd6bdc5ccd162021a0)
- Add API interface for last-login modifications. [6fef6f7ba](https://github.com/fedora-infra/tahrir-api/commit/6fef6f7badc67e73d366831ebc3bd09c3b1d7351)
- Make the note_login signature symmetric with get_person. [fb6f2b6c8](https://github.com/fedora-infra/tahrir-api/commit/fb6f2b6c8eb68aa1c8a35dfe54f52c0cf44f3209)
- Merge pull request #22 from fedora-infra/feature/add-last-login [3798a82d7](https://github.com/fedora-infra/tahrir-api/commit/3798a82d798688c663ed39239a22ed47e013118a)

## Version 0.3.0

- Clean up readme. [79fca2522](https://github.com/fedora-infra/tahrir-api/commit/79fca2522d324a80b827df69d845d8cd327662d1)
- Harsher slugification. [0f35df3a3](https://github.com/fedora-infra/tahrir-api/commit/0f35df3a33552092c9271ec9ec81b19d058d8da0)
- Add a new column to the persons model to keep track of rank. [7fa90759f](https://github.com/fedora-infra/tahrir-api/commit/7fa90759fdcfc8a96b48331ac9d43aba100db419)
- Add failing test for cached ranking. [e3a19392c](https://github.com/fedora-infra/tahrir-api/commit/e3a19392c2d00699995733acbcd15adcc3a5e648)
- Isolate those tests a little more. [e0c702ed4](https://github.com/fedora-infra/tahrir-api/commit/e0c702ed425cd1fa17ca53720d593aa9b79c6d41)
- Add a \_\_repr\_\_ to make debugging tests easier. [be0ffc229](https://github.com/fedora-infra/tahrir-api/commit/be0ffc2297674a599c674cb1340b53de7899c067)
- Recalculate and cache rank each time a new assertion is awarded. [f36fc6cdb](https://github.com/fedora-infra/tahrir-api/commit/f36fc6cdb1419912995697216635bbd6ae27b0b2)
- Expose a Person\'s rank in \_\_json\_\_. [c948f722c](https://github.com/fedora-infra/tahrir-api/commit/c948f722c13d3d6427dddcb36bb13d2945c2dfc7)
- Accept a notification callback and invoke it when rank changes. [a1ba93054](https://github.com/fedora-infra/tahrir-api/commit/a1ba93054dc25604511eca42416cd79099eccf06)
- Remove spurious backslash. [9e30a3e81](https://github.com/fedora-infra/tahrir-api/commit/9e30a3e81e8188442d1e07e4bf7c476947a251e9)
- Simplify that adjust_ranks call. [c899188d6](https://github.com/fedora-infra/tahrir-api/commit/c899188d6ef8b7e34d4ed22ec1c5de86aba144cc)
- Add a test for pre-existing users with no cached rank. [4d5db0f95](https://github.com/fedora-infra/tahrir-api/commit/4d5db0f95a9e780b7e0ee232fb0dd9e25c34f569)
- Additionally, send the badge award message too. Because that just makes sense. [0e6d5b22c](https://github.com/fedora-infra/tahrir-api/commit/0e6d5b22cece05f541d0162c3480401686b7b122)
- Introduce timelimits to the leaderboard maker. [31d67a598](https://github.com/fedora-infra/tahrir-api/commit/31d67a5989fca0688682152896719700eb931ed5)
- Also.. watch out for these. [46c9e7389](https://github.com/fedora-infra/tahrir-api/commit/46c9e7389d92ec4abf04ff96d026ad01de501202)
- Revert \"Also.. watch out for these.\" [7d1dd0d62](https://github.com/fedora-infra/tahrir-api/commit/7d1dd0d62c16b1949631a3361e442e3a2d6e6a62)
- Change that fedmsg topic from \"update\" to \"advance\" (since it will always be advancing, and we never emit messages for rank slipping). [8b6be130e](https://github.com/fedora-infra/tahrir-api/commit/8b6be130e66c8780439b0c081f1353ec8b01f713)
- Add a comment on the meaning of the \'start\' and \'stop\' parameters. [0dd45b85a](https://github.com/fedora-infra/tahrir-api/commit/0dd45b85a8fc6d71bcf29a323239b9bfd0649a84)
- Add a docstring for \_adjust_ranks. [2bc1d8eda](https://github.com/fedora-infra/tahrir-api/commit/2bc1d8edad98f21c1acc430c43f1ddb235b4d711)
- Explicitly label the sq.func(\'count\') interface. [bf2994d8c](https://github.com/fedora-infra/tahrir-api/commit/bf2994d8c6b057e06e3bba0fcba5980f67b13cf1)
- Nuke unicode_literals. [4bdbe3e98](https://github.com/fedora-infra/tahrir-api/commit/4bdbe3e98ae3f08d04e4d545e71feb9c71bd8ac6)
- Make ranking-tie test a little more forgiving since database ordering is undefined. [8bb7db1fd](https://github.com/fedora-infra/tahrir-api/commit/8bb7db1fd6220543669b5e43667baa29be5c59ef)
- Add a note to the comment about null rank. [899564420](https://github.com/fedora-infra/tahrir-api/commit/899564420f88fd5f1bd6f1734e2b9e89c38f63fa)
- assert_in fails on py2.6, so roll our own. [f296da1ec](https://github.com/fedora-infra/tahrir-api/commit/f296da1ecd79fcb19d3eaef9fc0b7a79c5a0a46a)
- Merge pull request #19 from fedora-infra/feature/ranking [b23db318c](https://github.com/fedora-infra/tahrir-api/commit/b23db318c4dfbd289cef93549b81901be1038b57)

## Version 0.2.8

- Unfinished get_badges_from_tags code from yesterday. [94bd55030](https://github.com/fedora-infra/tahrir-api/commit/94bd550300a752d135e19151d0bee7afe6a17282)
- Merge branch \'develop\' into feature/badges-from-tags [e82b15a8f](https://github.com/fedora-infra/tahrir-api/commit/e82b15a8f024f287ce60066b1ee7866337447190)
- More progress on badges_from_tags, just gotta figure out this last part\... [d1d020dbf](https://github.com/fedora-infra/tahrir-api/commit/d1d020dbf616eee8070bf777d6eacd880142f478)
- Woo, get_badges_from_tags method is working! [7589178a1](https://github.com/fedora-infra/tahrir-api/commit/7589178a1b70d1697eef29860d1eaa093842f840)
- Merge branch \'feature/badges-from-tags\' into develop [d87ea66ae](https://github.com/fedora-infra/tahrir-api/commit/d87ea66ae36fcf8cd943180a4b679bb3de148500)
- Misplaced paren. [b3478f916](https://github.com/fedora-infra/tahrir-api/commit/b3478f916ab42de15376405a768005dbc9fd4d19)
- Fix bug where duplicate badges were returned by get_badges_from_tags. [df64ba362](https://github.com/fedora-infra/tahrir-api/commit/df64ba3626e791f19acddfeb17122c9f64c8669a)
- Update dbapi.py [286a57dd2](https://github.com/fedora-infra/tahrir-api/commit/286a57dd26cce4a9a40f5567f319de88c04527ad)
- Implement Threebean\'s idea for match_all, with a few tweaks. Tests will still not pass, because we need to make \"contains\" look for whole words, and not just parts. [0c4a50abe](https://github.com/fedora-infra/tahrir-api/commit/0c4a50abe327db0a03703e240856f0f480077d9b)
- Add a query for opt-out to the api. [455499e48](https://github.com/fedora-infra/tahrir-api/commit/455499e48b8ffd56b7072d79775c98b9e592f335)
- Remove q debugging from tags test and enable it. Will still fail. [a25fdc0f0](https://github.com/fedora-infra/tahrir-api/commit/a25fdc0f0b1d1fe0d86cb8ecb7624d3ecc1bedc9)
- Make sure tags string has a trailing comma when adding a badge. [c802d8000](https://github.com/fedora-infra/tahrir-api/commit/c802d80009830c92ac9774cfa842773612cedd5f)
- Make sure tags actually exists before running .endswith() on it. [775ab1dc0](https://github.com/fedora-infra/tahrir-api/commit/775ab1dc0359aa4a247a195a440af614fc085433)
- Complete get_badges_from_tags, and all tests are passing! :D [41f16bb0d](https://github.com/fedora-infra/tahrir-api/commit/41f16bb0d57b320eb1cf15f5f8586b0047c42441)
- Merge pull request #18 from Qalthos/patch-1 [9f187462c](https://github.com/fedora-infra/tahrir-api/commit/9f187462c542ebbd0a51f822b55900ed3aaf415c)

## Version 0.2.7

- Datetime objects are not JSON serializable. [a9ccdc8c6](https://github.com/fedora-infra/tahrir-api/commit/a9ccdc8c6f847c197f5ae01b7dc953ec73e22009)
- Add get_invitation method to get an invite by its unique ID. [585b39e98](https://github.com/fedora-infra/tahrir-api/commit/585b39e985b8eb61a9b4e1de6fe87347f14b8a0b)
- Fix comical bug. [6000d623a](https://github.com/fedora-infra/tahrir-api/commit/6000d623adb7eec7451faa96868caa7fdb17e048)
- Make add_badge always return a smart id. [78e13b4da](https://github.com/fedora-infra/tahrir-api/commit/78e13b4da9efe0537c47fafa501d1cc5780e66f3)
- Actually use that badge_id. [a90203a67](https://github.com/fedora-infra/tahrir-api/commit/a90203a6776166353743bc474718420744dc087e)

## Version 0.2.6

- Allow our caller to pass in an already created session object. [2620f7bb9](https://github.com/fedora-infra/tahrir-api/commit/2620f7bb951f56fb11dd57d598a0bb657cf11c51)
- Be less odd. [d710209d8](https://github.com/fedora-infra/tahrir-api/commit/d710209d8b98f52030caee1e09cc8e6dba49dc37)
- Autocommit after certain method calls, but only when configured to do so. [257ec1b5e](https://github.com/fedora-infra/tahrir-api/commit/257ec1b5ede62c8ee3597f7ac3b540bff2773f38)
- Make get person/badge and badge/person exists methods case-insensitive. [90a82a97f](https://github.com/fedora-infra/tahrir-api/commit/90a82a97fec6678e53bd503a5bd8940f2daaa8bf)
- Make get_assertions_by_badge case-insensitive. [e07af017c](https://github.com/fedora-infra/tahrir-api/commit/e07af017c35e056af372ec9e017cc5576ef07347)
- PEP 8. [88f89f839](https://github.com/fedora-infra/tahrir-api/commit/88f89f839ea652e9521606828312692da3fec2fe)
- Add method to get invitations by issuer ID. [8160010c4](https://github.com/fedora-infra/tahrir-api/commit/8160010c41b99787e5d6cdaec74f041dbba30624)
- Invitations have persons as issuers, not Issuers. [7de2e7b3c](https://github.com/fedora-infra/tahrir-api/commit/7de2e7b3c9adca9129abf85c6b01484cda020f58)

## Version 0.2.5

- Make users\' nicknames unique. [fa310e8bb](https://github.com/fedora-infra/tahrir-api/commit/fa310e8bb584239f6596cb2962ded4aaf9086811)
- 0.2.5 [981b97558](https://github.com/fedora-infra/tahrir-api/commit/981b97558e1bcce8c4e032ae83dc684836da38ac)

## Version 0.2.4

- Add get_all methods for models that didn\'t have them. [936eb3516](https://github.com/fedora-infra/tahrir-api/commit/936eb3516854e996ba8f64efb0e0cea0924cdf6c)
- Uniform test names (where possible). [f8d37261e](https://github.com/fedora-infra/tahrir-api/commit/f8d37261e30c180aa17cb011d39d459871474c24)
- Add get_assertions_by_badge. [a11358bc4](https://github.com/fedora-infra/tahrir-api/commit/a11358bc4a57ba1b363e734db0311187e03595a9)
- Adjust some indentation. [bc0eb0cc4](https://github.com/fedora-infra/tahrir-api/commit/bc0eb0cc4e960e0f6b3a914b150b4b1082832481)
- PEP 8. [1d9adc3f3](https://github.com/fedora-infra/tahrir-api/commit/1d9adc3f3f7dc915ce3531f6416b00613c9a7647)
- Fix a mistake in that function I just added. [284fc4f2e](https://github.com/fedora-infra/tahrir-api/commit/284fc4f2e6e7db330b3ad7c0c6ccdc19877ceda7)

## Version 0.2.3

- Fix syntax error in alembic script. [3634d46c1](https://github.com/fedora-infra/tahrir-api/commit/3634d46c1676db977eb5c695def6c1e9af54c338)
- persons.id is actually an integer, so this foreign key must match. [99088b584](https://github.com/fedora-infra/tahrir-api/commit/99088b58404b2432a394b7afd49ab6bef1bde6ab)
- Alembic upgrade script to fix foreign key mismatch. [d19a0a9a5](https://github.com/fedora-infra/tahrir-api/commit/d19a0a9a5416cc9ad174fb474c09430e1e9ce5bc)
- Patch to allow creating a Person with a website and a bio, as well. [19311fd8d](https://github.com/fedora-infra/tahrir-api/commit/19311fd8ddd376cfb1a54bb173c493b18305c362)
- Allow add_badge to take tags. [57b32e6dd](https://github.com/fedora-infra/tahrir-api/commit/57b32e6dd54567621516e7055a2159115a5cdc64)
- Add two new columns for Person we will need. [43bce48cf](https://github.com/fedora-infra/tahrir-api/commit/43bce48cf261b849db9207e24f87fe864cdd2b55)
- Alembic script for the last DB upgrade. [b048918b4](https://github.com/fedora-infra/tahrir-api/commit/b048918b4939f533bb539eb25faeeb7d8a9d943b)
- Merge pull request #17 from fedora-infra/feature/person.created_on [b572ea3e7](https://github.com/fedora-infra/tahrir-api/commit/b572ea3e76c6dd21f89f37b21570ebb26c600212)
- Merge pull request #16 from fedora-infra/feature/foreign-key-mismatch [58b10f435](https://github.com/fedora-infra/tahrir-api/commit/58b10f435c63cc7794b70985635820050a93aa61)
- Put things in a straight line. [b8b008178](https://github.com/fedora-infra/tahrir-api/commit/b8b008178779481c8e192b0269ddc61a468c2287)

## Version 0.2.2

- Include alembic stuff and tests when we do a release to pypi. [5f7a6e23a](https://github.com/fedora-infra/tahrir-api/commit/5f7a6e23aae4dd5e923a1a427f1dc41108fd19c7)

## Version 0.2.1

- Allow add_person to set the nickname. [0a6daea03](https://github.com/fedora-infra/tahrir-api/commit/0a6daea03df16937a7fd1cafdcf46ec5a420c123)
- person_exists should accept other arguments. [0f53c9154](https://github.com/fedora-infra/tahrir-api/commit/0f53c91545456c9d026e6298f4c5cde9fc6a5ccb)
- Merge pull request #12 from fedora-infra/feature/nickname-setting [09ad98118](https://github.com/fedora-infra/tahrir-api/commit/09ad981182aa63e37623df2da989d69cecb600eb)
- Allow getting a user by id and nickname. [be32cb9c2](https://github.com/fedora-infra/tahrir-api/commit/be32cb9c2cedccd015478f01e9fbb4c862b5ab08)
- Merge pull request #13 from fedora-infra/feature/nickname-getting [cda6a4611](https://github.com/fedora-infra/tahrir-api/commit/cda6a4611d646e09f2f9f0e580b9a11bda2b5f5b)
- Fix typo. [c7c369750](https://github.com/fedora-infra/tahrir-api/commit/c7c3697502044751d8e24ff1ee59b602eb9029f3)
- Update link to Tahrir in readme. [344fdbc11](https://github.com/fedora-infra/tahrir-api/commit/344fdbc1147d9c09e86120630d40c7d2731708ed)
- Stop leaking sqlalchemy sessions. Fixes #14. [ab1de52e7](https://github.com/fedora-infra/tahrir-api/commit/ab1de52e7ce7d8f36e43d95c9fc2bc7013f79364)
- Merge pull request #15 from fedora-infra/feature/stop-session-leak [63dc66811](https://github.com/fedora-infra/tahrir-api/commit/63dc66811981de3d39ea6d37d23b7df985b8380d)
- PEP8. [71c7cb91d](https://github.com/fedora-infra/tahrir-api/commit/71c7cb91d893c9b752553b758b4e3538539b2236)

## Version 0.2.0

- Remove the need for a \"tahrir.salt\" config value. [3d44dc91f](https://github.com/fedora-infra/tahrir-api/commit/3d44dc91f61fdbc49b57714eb951bee52289cd86)
- Remove an old print statement. [bb5ecf9f0](https://github.com/fedora-infra/tahrir-api/commit/bb5ecf9f043b1d0f2f114e73e52c094fe0a482c7)
- Merge pull request #10 from fedora-infra/feature/simple-salts [9a1e415c7](https://github.com/fedora-infra/tahrir-api/commit/9a1e415c7d551da69f266b799c9aaa8bb3cae9ac)
- add initial alembic files, point at tahrir.db, and basic readme [e434673c7](https://github.com/fedora-infra/tahrir-api/commit/e434673c7622156d014296cb6da827a62c786eb5)
- Add swap file extensions to .gitignore [1d6579c73](https://github.com/fedora-infra/tahrir-api/commit/1d6579c738ba306f5e33c9fe50c8b9c186cd30ee)
- Make Alembic run migrations as a transaction, rolling back on OperationError. Also add a migration script to add a column. [f661a7c62](https://github.com/fedora-infra/tahrir-api/commit/f661a7c6280d7d359aa58ed921ca16d73126e364)
- Print repr() of OperationalError. [5ae3e40e2](https://github.com/fedora-infra/tahrir-api/commit/5ae3e40e26c48be1cf584276ebce74347740dd0c)
- Add 3 more Alembic scripts to complete Tahrir model changes for now. [46a4b2f59](https://github.com/fedora-infra/tahrir-api/commit/46a4b2f5972c67668cf5f42e8983d680a2672b66)
- Merge branch \'feature/alembic\' into develop [d33a96a31](https://github.com/fedora-infra/tahrir-api/commit/d33a96a3169b3a8b2679527975361bb0308bcefa)
- Update models to match Alembic changes. [ab28f4c14](https://github.com/fedora-infra/tahrir-api/commit/ab28f4c14782605f571f8451f4db0a4135682af2)
- Make created_on default values be the current datetime. [987aa7bcc](https://github.com/fedora-infra/tahrir-api/commit/987aa7bccfe8c11ff57566860b34484c0ce6286e)
- Alembic script to add created_by to invitations table. [d51427e9e](https://github.com/fedora-infra/tahrir-api/commit/d51427e9e11165cc01d2981725a7f560550ab2f5)
- Add invitations table created_by field to model. Fixes Tahrir #58. [55d8803d9](https://github.com/fedora-infra/tahrir-api/commit/55d8803d9c3296b085f136f29a0e132fc1075aff)
- Merge branch \'feature/issue-58\' into develop [6842648e4](https://github.com/fedora-infra/tahrir-api/commit/6842648e44c38cb781825cbd64babddb6f90aba0)
- Make Alembic scripts properly include nullable args. (Thanks, \@puiterwijk!) [47c14055a](https://github.com/fedora-infra/tahrir-api/commit/47c14055aab1970d0abd8b003cfe811b1c796794)
- Make issued_on in assertions table not nullable and set default to datetime.now. [57b03be29](https://github.com/fedora-infra/tahrir-api/commit/57b03be29f7e68490d4ead4bc29b497c8cb8485b)
- Fix failing test (was failing on add_invitation). [1015377cd](https://github.com/fedora-infra/tahrir-api/commit/1015377cd5e16d390c89d0b19cd8fcbe6eaab758)
- Fix unicode warning thrown in tests (thanks \@Qalthos!) [ee3b008bd](https://github.com/fedora-infra/tahrir-api/commit/ee3b008bd773d8472b60ecf213298c5f6c59e8a1)
- Add get_all_assertions and get_all_persons methods. [5a1e07ae2](https://github.com/fedora-infra/tahrir-api/commit/5a1e07ae26d148fd90c54ab26e68068523555aa8)
- Fix get_assertions_by_email so it actually functions. [42fe14005](https://github.com/fedora-infra/tahrir-api/commit/42fe14005c059f557d582c39c02db2463b0388b2)
- Add get_person_email and make person_exists take an email OR id. [f056f26d7](https://github.com/fedora-infra/tahrir-api/commit/f056f26d7cb039855862b925d9c9d06d60b461e3)
- Merge pull request #11 from fedora-infra/feature/TahrirDatabase-improvements [e2b485c9e](https://github.com/fedora-infra/tahrir-api/commit/e2b485c9e5e14d15bd51625a2617178823de03c3)
