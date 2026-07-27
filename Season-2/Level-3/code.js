// Welcome to Secure Code Game Season-2/Level-3!
// Follow the instructions below to get started:
// 1. test.js is passing but the code here is vulnerable
// 2. Review the code. Can you spot the bugs(s)?
// 3. Fix the code.js but ensure that test.js passes
// 4. Run hack.js and if passing then CONGRATS!
// 5. If stuck then read the hint
// 6. Compare your solution with solution.js
const express = require("express");
const bodyParser = require("body-parser");
const libxmljs = require("libxmljs");
const app = express();
app.use(bodyParser.json());
app.use(bodyParser.text({ type: "application/xml" }));

// The /ufo/upload endpoint and the hidden ".admin" command-execution feature
// have been removed entirely. They served no legitimate purpose for this
// service and only existed to plant a file (via unrestricted upload) that
// could later be read back through the XXE vulnerability below and
// executed via a hidden backdoor - a textbook attack chain. The correct fix
// is to remove this unnecessary attack surface rather than try to patch it.

app.post("/ufo", (req, res) => {
  const contentType = req.headers["content-type"];
  if (contentType === "application/json") {
    console.log("Received JSON data:", req.body);
    res.status(200).json({ ufo: "Received JSON data from an unknown planet." });
  } else if (contentType === "application/xml") {
    try {
      // Reject any DOCTYPE/ENTITY declarations outright. XXE defenses that
      // merely try to disable entity substitution are not sufficient on
      // their own (behavior can vary by parser/version), so instead we
      // refuse to process any XML that declares a DTD or entity at all -
      // an allow-list style defense rather than trying to block-list
      // specific dangerous entity payloads.
      if (/<!DOCTYPE/i.test(req.body) || /<!ENTITY/i.test(req.body)) {
        throw new Error("DOCTYPE/ENTITY declarations are not allowed");
      }

      const xmlDoc = libxmljs.parseXml(req.body, {
        replaceEntities: false,
        recover: false,
        nonet: true,
      });
      console.log("Received XML data from XMLon:", xmlDoc.toString());
      const extractedContent = [];
      xmlDoc
        .root()
        .childNodes()
        .forEach((node) => {
          if (node.type() === "element") {
            extractedContent.push(node.text());
          }
        });
      res
        .status(200)
        .set("Content-Type", "text/plain")
        .send(extractedContent.join(" "));
    } catch (error) {
      console.error("XML parsing or validation error:", error.message);
      res.status(400).type("text/plain").send("Invalid XML: " + error.message);
    }
  } else {
    res.status(405).send("Unsupported content type");
  }
});
const PORT = process.env.PORT || 3000;
const server = app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
module.exports = server;
