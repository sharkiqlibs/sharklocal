# Compatibility

This table lists known vacuum models and their support for the REST and MQTT transports.
Visit a model's details page to see the full feature-level compatibility matrix for that model.

This compatibility is reported from users in the community and is not guaranteed.

> **Adding a new model?**
> The goal is to identify both supported and known unsupported models. This allows us to track and add new mappings targeted at specific models. Please open a PR with the following changes to contribute to this list.
>
> 1. Create `/docs/compatibility/{model}.md` using the template in [`/docs/compatibility/template.md`](/docs/compatibility/template.md) as a reference.
> 2. Add a row to the table below with the model, transport support, and a link to the new file.
>
> Hint: You can [use the CLI](/docs/cli.md#Compatibility-Testing) to generate this automatically.

| Model        | REST | MQTT | Details                                                 |
| ------------ | :--: | :--: | ------------------------------------------------------- |
| `AV2510SXUS` |  ❌  |  ✅  | [Details](/docs/compatibility/AV2510SXUS.md)            |
| `AV251WAXUS` |  ❌  |  ✅  | [Details](/docs/compatibility/AV251WAXUS.md)            |
| `RV1001AEC`  |  ❌  |  ❌  | [Details](/docs/compatibility/RV1001AEC.md)             |
| `RV1100ARUS` |  ❌  |  ✅  | [Details](/docs/compatibility/RV1100ARUS_AV1110ARUS.md) |
| `RV2001DRUS` |  ✅  |  ❌  | [Details](/docs/compatibility/RV2001DRUS.md)            |
| `RV2310CGUS` |  ❌  |  ✅  | [Details](/docs/compatibility/RV2310CGUS.md)            |
| `RV2500S0EU` |  ❌  |  ✅  | [Details](/docs/compatibility/RV2500S0EU.md)            |
| `RV2600LKEU` |  ❌  |  ✅  | [Details](/docs/compatibility/RV2600LKEU.md)            |
| `RV2610BFCA` |  ❌  |  ✅  | [Details](/docs/compatibility/RV2610BFCA.md)            |
| `RV2820VEUK` |  ❌  |  ❌  | [Details](/docs/compatibility/RV2820VEUK.md)            |
| `RV2820VEUS` |  ❌  |  ❌  | [Details](/docs/compatibility/RV2820VEUS.md)            |
| `UR1100SRUS` |  ❌  |  ✅  | [Details](/docs/compatibility/UR1100SRUS.md)            |
| `UR2360EEUS` |  ❌  |  ❌  | [Details](/docs/compatibility/UR2360EEUS.md)            |
| `UR2500SR`   |  ❌  |  ✅  | [Details](/docs/compatibility/UR2500SR_UR250BEXUS.md)   |
